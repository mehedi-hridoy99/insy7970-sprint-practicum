import argparse
import csv
from pathlib import Path


def inspect_csv(csv_path: Path, preview_rows: int = 5) -> dict:
    with csv_path.open(newline="", encoding="utf-8-sig") as file:
        reader = csv.reader(file)
        header = next(reader, [])
        rows = list(reader)

    missing = summarize_missing_values(header, rows)

    return {
        "path": csv_path,
        "columns": header,
        "row_count": len(rows),
        "preview": rows[:preview_rows],
        "missing": missing,
    }


def summarize_missing_values(columns: list[str], rows: list[list[str]]) -> list[dict]:
    summary = []
    row_count = len(rows)

    for index, column in enumerate(columns):
        missing_count = 0
        for row in rows:
            value = row[index] if index < len(row) else ""
            if not value.strip():
                missing_count += 1

        missing_percent = (missing_count / row_count * 100) if row_count else 0
        summary.append(
            {
                "column": column,
                "missing_count": missing_count,
                "missing_percent": missing_percent,
            }
        )

    return summary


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

    print("Missing values:")
    for item in summary["missing"]:
        print(
            f"- {item['column']}: "
            f"{item['missing_count']} missing "
            f"({item['missing_percent']:.1f}%)"
        )

    most_missing = max(
        summary["missing"],
        key=lambda item: item["missing_count"],
        default=None,
    )
    if most_missing:
        print("Most missing values:")
        print(
            f"- {most_missing['column']}: "
            f"{most_missing['missing_count']} missing "
            f"({most_missing['missing_percent']:.1f}%)"
        )


def main():
    parser = argparse.ArgumentParser(description="Inspect a CSV file.")
    parser.add_argument("csv_path", help="Path to the CSV file to inspect.")
    args = parser.parse_args()

    summary = inspect_csv(Path(args.csv_path))
    print_summary(summary)


if __name__ == "__main__":
    main()
