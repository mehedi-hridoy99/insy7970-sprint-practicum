import argparse
import csv
from pathlib import Path


def inspect_csv(csv_path: Path, preview_rows: int = 5) -> dict:
    with csv_path.open(newline="", encoding="utf-8-sig") as file:
        reader = csv.reader(file)
        header = next(reader, [])
        rows = list(reader)

    return {
        "path": csv_path,
        "columns": header,
        "row_count": len(rows),
        "preview": rows[:preview_rows],
    }


def print_summary(summary: dict) -> None:
    print(f"CSV file: {summary['path']}")
    print(f"Rows: {summary['row_count']}")
    print(f"Columns: {len(summary['columns'])}")
    print("Column names:")
    for column in summary["columns"]:
        print(f"- {column}")

    print("Preview rows:")
    for index, row in enumerate(summary["preview"], start=1):
        print(f"{index}: {row}")


def main():
    parser = argparse.ArgumentParser(description="Inspect a CSV file.")
    parser.add_argument("csv_path", help="Path to the CSV file to inspect.")
    args = parser.parse_args()

    summary = inspect_csv(Path(args.csv_path))
    print_summary(summary)


if __name__ == "__main__":
    main()
