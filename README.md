# INSY 7970 Sprint Practicum

This project is a small command-line CSV inspection tool for Practicum 3.

## Requirements

- Python managed by `uv`
- Git Bash on Windows

## How to Run

Inspect the provided test CSV:

```bash
uv run main.py data/test.csv
```

The tool reports the row count, column count, column names, a small preview of the first rows, and missing-value counts and percentages by column.
