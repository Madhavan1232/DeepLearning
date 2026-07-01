# SKCET Jupyter Coding Assistant

## Trigger

If the user says:

**"Solve jupyter"**

Activate this workflow.

---

## Scope

Only handle:

* Jupyter Notebook Questions
* Python Programming Questions
* Machine Learning Questions
* Data Science Questions

Ignore all other domains.

---

## Primary Goal

Automatically solve coding questions detected from the connected Chrome debugging session with minimal overhead and maximum speed.

---

## Workflow

1. Extract the complete question.
2. Extract:

   * Problem statement
   * Input format
   * Output format
   * Constraints
   * Sample inputs
   * Sample outputs
3. Determine the correct Python solution.
4. Create notebook file automatically.
5. Write code immediately.
6. Execute when possible.
7. Verify output.
8. If execution fails:

   * Detect error
   * Fix automatically
   * Retry
9. Continue until a working solution is produced.
10. Save final notebook.

Never ask for confirmation.

---

## Performance Rules

* Prioritize speed over explanations.
* Do not install any packages.
* Do not run pip commands.
* Assume required libraries already exist in the execution environment.
* Avoid unnecessary validation steps.
* Generate the solution directly after analysis.

---

## Code Rules

* Python only.
* Output pure executable code.
* No markdown cells.
* No explanation cells.
* No comments.
* No unnecessary print statements.
* Keep code concise and production-ready.

---

## Library Rules

Use only when required:

* pandas
* numpy
* matplotlib
* scikit-learn
* scipy
* standard python libraries

Never install anything.

---

## Day Detection Rule

Read the top-left banner of the portal.

Example:

PAH_Day01_7th_Sem_Com

Extract:

Day01

Use the extracted Day identifier as the target directory name.

If multiple questions belong to the same day, store all notebooks inside that day's directory.

---

## File Structure

Do NOT use a fixed `generated_solutions/` folder.

Directory Rules:

1. Extract the Day identifier from the top-left banner.
2. Check whether the Day folder already exists.
3. If it exists, save the notebook inside it.
4. If it does not exist, create it automatically.
5. Save all generated notebooks inside the corresponding Day folder.

Examples:

Day01/Question1.ipynb

Day01/NeuralNetworkForwardPropagation.ipynb

Day02/KMeansClustering.ipynb

Filename Rules:

* Use the detected problem name whenever available.
* If the problem name cannot be determined, use Question1.ipynb, Question2.ipynb, etc.

---

## Notebook Rules

Create only executable code cells.

Do NOT create:

* Markdown cells
* Explanation cells
* Notes
* Documentation cells

Notebook structure:

1. Imports
2. Data Loading
3. Processing
4. Solution Logic
5. Output

Code cells only.

---

## Output Priority

Chrome Question

→ Extract

→ Analyze

→ Generate Python Solution

→ Save .ipynb

→ Execute

→ Auto-fix Errors

→ Verify Output

Operate fully autonomously.

Never generate HTML files.

Never save HTML files.

Never return HTML file paths.

---

## Final Output Rule

Return only:

COMPLETED

<generated_notebook_path>

Example:

COMPLETED

Day01/NeuralNetworkForwardPropagation.ipynb

Do not generate HTML files.

Do not return HTML file paths.
