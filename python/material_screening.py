#!/usr/bin/env python3
"""Material screening using only the Python standard library."""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "synthetic" / "material_properties.csv"
OUTPUT = ROOT / "outputs" / "tables" / "material_screening_scores.csv"


@dataclass
class Material:
    material: str
    family: str
    density_kg_m3: float
    yield_strength_mpa: float
    elastic_modulus_gpa: float
    thermal_conductivity_w_mk: float
    embodied_carbon_kg_co2e_per_kg: float
    recyclability_score: float

    @property
    def strength_to_weight(self) -> float:
        return self.yield_strength_mpa / self.density_kg_m3

    @property
    def stiffness_to_weight(self) -> float:
        return self.elastic_modulus_gpa / self.density_kg_m3


def read_materials(path: Path = DATA) -> list[Material]:
    with path.open(newline="", encoding="utf-8") as handle:
        rows = csv.DictReader(handle)
        return [
            Material(
                material=row["material"],
                family=row["family"],
                density_kg_m3=float(row["density_kg_m3"]),
                yield_strength_mpa=float(row["yield_strength_mpa"]),
                elastic_modulus_gpa=float(row["elastic_modulus_gpa"]),
                thermal_conductivity_w_mk=float(row["thermal_conductivity_w_mk"]),
                embodied_carbon_kg_co2e_per_kg=float(row["embodied_carbon_kg_co2e_per_kg"]),
                recyclability_score=float(row["recyclability_score"]),
            )
            for row in rows
        ]


def normalize(values: Iterable[float], value: float, inverse: bool = False) -> float:
    values = list(values)
    low, high = min(values), max(values)
    if high == low:
        score = 0.0
    else:
        score = (value - low) / (high - low)
    score = max(0.0, min(1.0, score))
    return 1.0 - score if inverse else score


def score_materials(materials: list[Material]) -> list[dict[str, str]]:
    stw_values = [m.strength_to_weight for m in materials]
    stiffness_values = [m.stiffness_to_weight for m in materials]
    carbon_values = [m.embodied_carbon_kg_co2e_per_kg for m in materials]

    scored: list[dict[str, str]] = []
    for m in materials:
        strength_score = normalize(stw_values, m.strength_to_weight)
        stiffness_score = normalize(stiffness_values, m.stiffness_to_weight)
        carbon_score = normalize(carbon_values, m.embodied_carbon_kg_co2e_per_kg, inverse=True)
        recyclability_score = m.recyclability_score

        total = (
            0.40 * strength_score
            + 0.20 * stiffness_score
            + 0.25 * carbon_score
            + 0.15 * recyclability_score
        )

        scored.append(
            {
                "material": m.material,
                "family": m.family,
                "strength_to_weight": f"{m.strength_to_weight:.6f}",
                "stiffness_to_weight": f"{m.stiffness_to_weight:.6f}",
                "screening_score": f"{total:.3f}",
            }
        )

    return sorted(scored, key=lambda row: float(row["screening_score"]), reverse=True)


def main() -> None:
    materials = read_materials()
    scores = score_materials(materials)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=scores[0].keys())
        writer.writeheader()
        writer.writerows(scores)

    print(f"Wrote {OUTPUT}")
    print("Top candidate:", scores[0]["material"], scores[0]["screening_score"])


if __name__ == "__main__":
    main()
