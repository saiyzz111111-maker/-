#!/usr/bin/env python3
"""Score SellerSprite-assisted Amazon US handbag opportunities."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path


SCORE_FIELDS = [
    "demand_score",
    "competition_score",
    "profit_score",
    "differentiation_score",
    "risk_score",
]

WEIGHTS = {
    "demand_score": 0.25,
    "competition_score": 0.20,
    "profit_score": 0.25,
    "differentiation_score": 0.20,
    "risk_score": 0.10,
}


def parse_score(row: dict[str, str], field: str, row_number: int) -> float:
    raw = (row.get(field) or "").strip()
    try:
        value = float(raw)
    except ValueError as exc:
        raise ValueError(f"Row {row_number}: {field} must be a number from 1 to 5.") from exc
    if value < 1 or value > 5:
        raise ValueError(f"Row {row_number}: {field} must be between 1 and 5.")
    return value


def calculate_total(row: dict[str, str], row_number: int) -> int:
    weighted = sum(parse_score(row, field, row_number) * WEIGHTS[field] for field in SCORE_FIELDS)
    return int(round(weighted * 20))


def recommendation_for(score: int) -> str:
    if score >= 85:
        return "proceed"
    if score >= 70:
        return "test"
    if score >= 55:
        return "watch"
    return "pass"


def score_file(input_path: str | Path, output_path: str | Path) -> int:
    input_path = Path(input_path)
    output_path = Path(output_path)
    with input_path.open(encoding="utf-8-sig", newline="") as source_file:
        reader = csv.DictReader(source_file)
        if not reader.fieldnames:
            raise ValueError("Input CSV has no header row.")
        missing = [field for field in SCORE_FIELDS if field not in reader.fieldnames]
        if missing:
            raise ValueError(f"Input CSV is missing score fields: {', '.join(missing)}")

        fieldnames = list(reader.fieldnames)
        for field in ["total_score_100", "recommendation"]:
            if field not in fieldnames:
                fieldnames.append(field)

        rows = []
        for index, row in enumerate(reader, start=2):
            total = calculate_total(row, index)
            row["total_score_100"] = str(total)
            row["recommendation"] = recommendation_for(total)
            rows.append(row)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8-sig", newline="") as output_file:
        writer = csv.DictWriter(output_file, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    return len(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description="Score SellerSprite handbag opportunities.")
    parser.add_argument("--input", required=True, help="Path to handbag-opportunities.csv")
    parser.add_argument("--output", required=True, help="Path to write the scored CSV")
    args = parser.parse_args()
    count = score_file(args.input, args.output)
    print(f"Scored {count} handbag opportunities -> {args.output}")


if __name__ == "__main__":
    main()
