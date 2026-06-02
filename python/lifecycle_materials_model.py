#!/usr/bin/env python3
"""Simplified material lifecycle carbon accounting."""

from __future__ import annotations

import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data" / "synthetic" / "lifecycle_inventory.csv"
OUTPUT = ROOT / "outputs" / "tables" / "lifecycle_materials_results.csv"


def main() -> None:
    rows = []
    with INPUT.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            kg = float(row["kg_material"])
            carbon = float(row["embodied_carbon_kg_co2e_per_kg"])
            recycled = float(row["recycled_content_fraction"])
            recovery = float(row["end_of_life_recovery_fraction"])
            service_life = float(row["service_life_years"])

            gross = kg * carbon
            recycled_content_credit = gross * recycled * 0.20
            recovery_credit = gross * recovery * 0.15
            net = gross - recycled_content_credit - recovery_credit
            annualized = net / service_life

            rows.append(
                {
                    "material": row["material"],
                    "gross_kg_co2e": f"{gross:.2f}",
                    "net_kg_co2e": f"{net:.2f}",
                    "annualized_kg_co2e_per_year": f"{annualized:.3f}",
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
