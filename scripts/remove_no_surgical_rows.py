#!/usr/bin/env python3
import csv
import os
from pathlib import Path

TARGET_DIR = Path(__file__).resolve().parents[1] / "concepts" / "simplified_narration"

PHRASES = [
    "No surgical content.",
    "No surgical concept present.",
    "no surgical content",
    "No surgical procedure discussed.",
    "No surgical information.",
    "No surgical core information provided.",
    "No surgical action is occurring.",
    "No surgical context.",
    "No surgical action.",
    "No surgical action",
    "No surgical information",
]

PHRASES_L = [p.lower() for p in PHRASES]


def row_has_phrase(row):
    for cell in row:
        cell_l = (cell or "").lower()
        for phrase in PHRASES_L:
            if phrase in cell_l:
                return True
    return False


def process_file(path: Path) -> int:
    tmp_path = path.with_suffix(path.suffix + ".tmp")
    removed = 0
    with path.open("r", encoding="utf-8", newline="") as src, tmp_path.open(
        "w", encoding="utf-8", newline=""
    ) as dst:
        reader = csv.reader(src)
        writer = csv.writer(dst)
        try:
            header = next(reader)
        except StopIteration:
            return 0
        writer.writerow(header)
        for row in reader:
            if row_has_phrase(row):
                removed += 1
                continue
            writer.writerow(row)
    os.replace(tmp_path, path)
    return removed


def main():
    if not TARGET_DIR.exists():
        raise SystemExit(f"Target dir not found: {TARGET_DIR}")
    total_removed = 0
    for path in sorted(TARGET_DIR.glob("*.csv")):
        removed = process_file(path)
        total_removed += removed
        print(f"{path.name}: removed {removed} rows")
    print(f"Total removed: {total_removed}")


if __name__ == "__main__":
    main()
