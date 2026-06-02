#!/usr/bin/env python3
"""Simple corrosion exposure scoring model using synthetic data."""

from __future__ import annotations

import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data" / "synthetic" / "corrosion_exposure.csv"
OUTPUT = ROOT / "outputs" / "tables" / "corrosion_risk_summary.csv"


def main() -> None:
    rows = []
    with INPUT.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            mass_loss = float(row["mass_loss_g_m2"])
            humidity = float(row["relative_humidity_percent"])
            temp = float(row["temperature_c"])
            risk_score = 0.60 * min(mass_loss / 50.0, 1.0) + 0.25 * (humidity / 100.0) + 0.15 * min(temp / 40.0, 1.0)
            rows.append(
                {
                    "material": row["material"],
                    "environment": row["environment"],
                    "mass_loss_g_m2": row["mass_loss_g_m2"],
                    "corrosion_risk_score": f"{risk_score:.3f}",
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
