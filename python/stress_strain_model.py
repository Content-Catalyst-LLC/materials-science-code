#!/usr/bin/env python3
"""Simple stress-strain analysis using standard-library CSV tools."""

from __future__ import annotations

import csv
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data" / "synthetic" / "stress_strain_samples.csv"
OUTPUT = ROOT / "outputs" / "tables" / "elastic_modulus_estimates.csv"


def linear_slope(points: list[tuple[float, float]]) -> float:
    """Least-squares slope through the origin for early elastic points."""
    numerator = sum(x * y for x, y in points)
    denominator = sum(x * x for x, _ in points)
    return numerator / denominator if denominator else 0.0


def main() -> None:
    grouped: dict[str, list[tuple[float, float]]] = defaultdict(list)
    with INPUT.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            strain = float(row["strain"])
            stress = float(row["stress_mpa"])
            if strain <= 0.002 and strain > 0:
                grouped[row["material"]].append((strain, stress))

    rows = []
    for material, points in grouped.items():
        slope_mpa = linear_slope(points)
        rows.append(
            {
                "material": material,
                "estimated_elastic_modulus_gpa": f"{slope_mpa / 1000:.2f}",
                "points_used": str(len(points)),
            }
        )

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {OUTPUT}")


if __name__ == "__main__":
    main()
