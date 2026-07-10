# Sprint 2: Missing-Value Percentages

## Problem Statement

Build on the CSV inspection tool by helping the user identify missing data in each column.

## User Requirements

1. The user can run the same CSV inspection command from Sprint 1.
2. The tool reports missing-value counts for each column.
3. The tool reports missing-value percentages for each column.
4. The output clearly identifies columns with the most missing values.
5. The Sprint 1 row count, column list, and row preview still work.

## Plan

Extend the existing CSV inspection command instead of creating a separate tool. Reuse the CSV reading logic from Sprint 1, then calculate missing-value counts and percentages by column. Treat empty cells and cells containing only spaces as missing. Keep the output readable in the terminal.

## Tasks

1. Update the CSV inspection logic to keep all rows available for missing-value analysis.
2. Add a helper that counts missing values for each column.
3. Calculate missing percentages using the total row count.
4. Print a missing-value summary after the Sprint 1 output.
5. Highlight the columns with the most missing values.
6. Update `README.md` so the run instructions mention the missing-value summary.
7. Run the tool against `data/test.csv` and confirm Sprint 1 output still appears.

## Out of Scope

1. Imputing, cleaning, or changing missing values.
2. Guessing data types or validating date formats.
3. Exporting reports to a separate file.
4. Interactive prompts or menus.
5. Advanced profiling beyond missing-value counts and percentages.

## Definition of Done

1. `uv run main.py data/test.csv` runs without an error.
2. The output still reports 262 rows and the column names from Sprint 1.
3. The output includes missing-value counts and percentages for each column.
4. The output identifies the columns with the most missing values.
5. The missing-value results are checked against an independent command or script.
6. The README describes the updated output.
7. The changes are inspected with Git before committing.
