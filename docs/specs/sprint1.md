# Sprint 1: Basic CSV Inspection

## Problem Statement

Build a Python command-line tool to inspect CSV files.

## User Requirements

1. The user can provide a CSV file path.
2. The tool reports the row count.
3. The project includes basic run instructions.
4. The tool reports the column names in the CSV file.
5. The tool shows a small preview of the first few data rows.

## Plan

Implement a small command-line interface in `main.py`. The script should accept one CSV file path argument, read the file with Python's standard `csv` module, and print a concise summary. The output should be simple enough to compare against terminal inspection commands such as `head`, `wc`, and `bat`.

## Tasks

1. Replace the default `main.py` message with a CSV inspection command.
2. Parse one required CSV path argument from the command line.
3. Read the CSV header and data rows using the standard library.
4. Print the CSV path, row count, column count, column names, and a preview of the first few rows.
5. Add basic usage instructions to `README.md`.
6. Run the tool against `data/test.csv` and compare the output with terminal inspection.

## Out of Scope

1. Cleaning or modifying the CSV data.
2. Advanced date parsing or type inference.
3. Charts, plots, or exported reports.
4. Handling every possible malformed CSV edge case.
5. Sprint 2 missing-value analysis.

## Definition of Done

1. `uv run main.py data/test.csv` runs without an error.
2. The output reports 262 data rows for `data/test.csv`.
3. The output lists the CSV column names.
4. The output shows a small preview of data rows.
5. `README.md` includes the basic command to run the tool.
6. The changes are inspected with Git before committing.
