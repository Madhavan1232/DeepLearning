import json, socket, base64, struct, time, sys

pageId = '209E11249693FEAE94D8EE0DC80DE8C4'

def ws_connect(host, port, path):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((host, port))
    key = base64.b64encode(b'RandomKey123456!').decode()
    handshake = (
        f'GET {path} HTTP/1.1\r\n'
        f'Host: {host}:{port}\r\n'
        f'Upgrade: websocket\r\n'
        f'Connection: Upgrade\r\n'
        f'Sec-WebSocket-Key: {key}\r\n'
        f'Sec-WebSocket-Version: 13\r\n\r\n'
    )
    s.send(handshake.encode())
    resp = b''
    while b'\r\n\r\n' not in resp:
        resp += s.recv(1)
    return s

def ws_send(s, msg):
    data = msg.encode('utf-8')
    length = len(data)
    frame = bytearray()
    frame.append(0x81)  # FIN + text
    mask = b'\x00\x00\x00\x00'
    if length < 126:
        frame.append(0x80 | length)
    elif length < 65536:
        frame.append(0x80 | 126)
        frame.extend(struct.pack('>H', length))
    else:
        frame.append(0x80 | 127)
        frame.extend(struct.pack('>Q', length))
    frame.extend(mask)
    # XOR with zero mask = unchanged
    frame.extend(data)
    s.send(bytes(frame))

def ws_recv_full(s, timeout=10):
    s.settimeout(timeout)
    all_data = b''
    try:
        while True:
            header = b''
            while len(header) < 2:
                header += s.recv(1)
            fin = (header[0] & 0x80) != 0
            opcode = header[0] & 0x0F
            masked = (header[1] & 0x80) != 0
            length = header[1] & 0x7F
            if length == 126:
                ext = b''
                while len(ext) < 2:
                    ext += s.recv(1)
                length = struct.unpack('>H', ext)[0]
            elif length == 127:
                ext = b''
                while len(ext) < 8:
                    ext += s.recv(1)
                length = struct.unpack('>Q', ext)[0]
            payload = b''
            while len(payload) < length:
                payload += s.recv(min(4096, length - len(payload)))
            all_data += payload
            if fin:
                break
    except socket.timeout:
        pass
    return all_data.decode('utf-8', errors='replace')

s = ws_connect('localhost', 9222, f'/devtools/page/{pageId}')
time.sleep(0.3)

# Enable Runtime
enable_cmd = json.dumps({'id': 0, 'method': 'Runtime.enable', 'params': {}})
ws_send(s, enable_cmd)
time.sleep(0.3)
ws_recv_full(s, timeout=2)

# Get full page text
js = "document.documentElement.innerText"
cmd = json.dumps({'id': 1, 'method': 'Runtime.evaluate', 'params': {'expression': js, 'returnByValue': True}})
ws_send(s, cmd)
time.sleep(1)
resp = ws_recv_full(s, timeout=8)

with open('page_content.txt', 'w', encoding='utf-8') as f:
    f.write(resp)

print("DONE - written to page_content.txt")
print(resp[:3000])
s.close()
