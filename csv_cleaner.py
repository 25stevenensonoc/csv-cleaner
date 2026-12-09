"""
CSV Cleaner - turns a messy spreadsheet into a clean one.

What it fixes:
  - Messy column names  ("  First Name " -> "first_name")
  - Extra spaces inside cells
  - Completely blank rows
  - Duplicate rows (case-insensitive)
  - Inconsistent capitalization in name/city columns
  - Phone numbers in mixed formats -> (555) 123-4567
  - Emails -> lowercase

Usage:
  python csv_cleaner.py messy_data.csv
  python csv_cleaner.py messy_data.csv -o cleaned.csv
"""

import argparse
import csv
import re
import sys
from pathlib import Path

TITLE_CASE_HINTS = ("name", "city", "state", "country")


def clean_header(header):
    header = re.sub(r"[^\w\s]", "", header.strip().lower())
    return re.sub(r"\s+", "_", header)


def clean_cell(value, column):
    value = re.sub(r"\s+", " ", (value or "").strip())
    if not value:
        return ""
    if "email" in column:
        return value.lower()
    if "phone" in column:
        digits = re.sub(r"\D", "", value)
        if len(digits) == 11 and digits.startswith("1"):
            digits = digits[1:]
        if len(digits) == 10:
            return f"({digits[:3]}) {digits[3:6]}-{digits[6:]}"
        return value
    if any(hint in column for hint in TITLE_CASE_HINTS):
        return value.title()
    return value


def clean_csv(input_path, output_path):
    with open(input_path, newline="", encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        try:
            raw_headers = next(reader)
        except StopIteration:
            sys.exit("Error: the file is empty.")
        rows = list(reader)

    headers = [clean_header(h) for h in raw_headers]
    stats = {"rows_in": len(rows), "blank": 0, "duplicates": 0}
    seen = set()
    cleaned = []

    for row in rows:
        row = (row + [""] * len(headers))[: len(headers)]
        row = [clean_cell(v, col) for v, col in zip(row, headers)]
        if not any(row):
            stats["blank"] += 1
            continue
        key = tuple(v.lower() for v in row)
        if key in seen:
            stats["duplicates"] += 1
            continue
        seen.add(key)
        cleaned.append(row)

    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(cleaned)

    print(f"Rows read:          {stats['rows_in']}")
    print(f"Blank rows removed: {stats['blank']}")
    print(f"Duplicates removed: {stats['duplicates']}")
    print(f"Rows saved:         {len(cleaned)}")
    print(f"Saved to:           {output_path}")


def main():
    parser = argparse.ArgumentParser(description="Clean up a messy CSV file.")
    parser.add_argument("input", help="path to the messy CSV file")
    parser.add_argument("-o", "--output", help="where to save the cleaned file")
    args = parser.parse_args()

    input_path = Path(args.input)
    if not input_path.exists():
        sys.exit(f"Error: can't find {input_path}")
    output_path = args.output or input_path.with_name(input_path.stem + "_cleaned.csv")
    clean_csv(input_path, output_path)


if __name__ == "__main__":
    main()
