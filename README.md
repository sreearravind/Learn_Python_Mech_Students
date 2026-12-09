# Python Project-Based Learning for Mechanical Engineering

This starter repository helps undergraduate mechanical engineering teams use
Python across different project tracks. The example data are synthetic and
domain-neutral; replace them with measurements relevant to your own project.

## Learning objectives

- Apply Python to engineering calculations and governing equations.
- Import, clean, and analyze experimental data.
- Use numerical methods, including linear fitting and integration.
- Communicate results with labeled technical visualizations and validation.

## Local setup

Install Python 3.10 or newer, then open a terminal in the repository root:

```bash
python -m venv .venv
```

Activate the environment with `source .venv/bin/activate` on macOS/Linux, or
`.venv\Scripts\activate` in Windows Command Prompt
(`.venv\Scripts\Activate.ps1` in PowerShell). Then install dependencies:

```bash
python -m pip install -r requirements.txt
python -m pytest
jupyter notebook
```

Open `notebooks/00_starter_template.ipynb`. Run its cells in order. Excel
`.xlsx` and `.xlsm` files are supported using `openpyxl`; the starter data are
CSV. Generated PNG figures are saved in `outputs/` and are ignored by Git.

## Repository layout

```text
problem_statements/               Instructor track placeholders
data/sample_experiment_data.csv   Synthetic example measurements
src/eng_utils.py                  Reusable data and plotting utilities
notebooks/00_starter_template.ipynb
projects/TEMPLATE_TEAM_SUBMISSION/ Student report template
tests/test_eng_utils.py           Utility tests
outputs/                          Generated figures (created as needed)
```

## Team Git workflow

1. Clone the repository and update your local `main` branch.
2. Create a team branch, for example `git switch -c team-1-materials`.
   Use the naming pattern `team-<number>-<topic>`.
3. Copy the submission template into a team-specific directory under
   `projects/`, make your changes, run the tests, and commit your work.
4. Push your branch with `git push -u origin team-1-materials` and open a Pull
   Request against `main`. Request review and address feedback with additional
   commits. Do not push directly to `main`.

## PBL milestones and evaluation

Instructors can fill in dates, deliverables, and assessment criteria.

| Milestone | Due date | Deliverable | Evaluation rubric / weight |
| --- | --- | --- | --- |
| Problem definition | TBD | TBD | TBD |
| Method and data plan | TBD | TBD | TBD |
| Analysis and validation | TBD | TBD | TBD |
| Final report and presentation | TBD | TBD | TBD |
