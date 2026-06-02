#!/usr/bin/env python3
"""Optional advanced materials dashboard outputs.

Requires:
    pip install -r requirements-advanced.txt
"""

from pathlib import Path

try:
    import pandas as pd
    import matplotlib.pyplot as plt
except ImportError as exc:
    raise SystemExit(
        "Advanced dependencies missing. Run: pip install -r requirements-advanced.txt"
    ) from exc


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "synthetic" / "material_properties.csv"
FIG_DIR = ROOT / "outputs" / "figures"


def main() -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(DATA)
    df["strength_to_weight"] = df["yield_strength_mpa"] / df["density_kg_m3"]

    ax = df.sort_values("strength_to_weight").plot(
        kind="barh",
        x="material",
        y="strength_to_weight",
        legend=False,
        title="Strength-to-weight screening score"
    )
    ax.set_xlabel("Yield strength / density")
    ax.figure.tight_layout()
    output = FIG_DIR / "strength_to_weight.png"
    ax.figure.savefig(output, dpi=160)
    print(f"Wrote {output}")


if __name__ == "__main__":
    main()
