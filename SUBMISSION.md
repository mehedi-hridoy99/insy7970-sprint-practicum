# Practicum 3 Submission

Operating system: Windows
Terminal used: Git Bash
Codex tool used: Codex Desktop
GitHub repository URL:

## Setup notes

Project folder path: `/d/INSY 7970 Summer 2026/Assignments/Practicum 3/insy7970-sprint-practicum`

Starting check: `uv run main.py` worked and printed `Hello from insy7970-sprint-practicum!`

`uv init` created a Python project with `pyproject.toml`, `README.md`, `main.py`, `.python-version`, `.gitignore`, and a local Git repository.

The `.gitignore` file excludes `.venv/`, `__pycache__/`, `.pytest_cache/`, `.ruff_cache/`, and `.DS_Store`.

## Sprint 1 summary

Codex prompt before editing the spec:

> Read docs/specs/sprint1.md. Help me expand this into a complete sprint spec with plan, tasks, out of scope items, and a definition of done. Do not edit code yet.

I defined the Sprint 1 user requirements around the smallest useful CSV inspection task. I kept the required items from the assignment: file path input, row count, and basic run instructions. I added column names and a small row preview because those are useful first checks when opening an unfamiliar CSV file.

Codex helped by separating the sprint into clear implementation tasks and a definition of done. That made the sprint easier to check before writing code.

Sprint 1 run command:

```bash
uv run main.py data/test.csv
```

The command ran successfully. It reported 262 rows, 19 columns, all column names, and a five-row preview. I checked `data/test.csv` with `wc -l` and `head`; `wc -l` showed 263 lines, which matches 262 data rows plus one header row.

File inspected: `data/test.csv`. I checked the header row and line count to confirm that the program output matched the source file.

The Sprint 1 definition of done was met. The tool accepted a CSV path, reported the expected row count, listed column names, and showed preview rows. The README includes the basic run command. I also reviewed the Git status and diff before committing.

## Sprint 2 summary

## Workflow reflection

## Practicum feedback

## Unresolved question

None at this time.
