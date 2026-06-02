#!/usr/bin/env python3
"""One-dimensional explicit diffusion teaching model."""

from __future__ import annotations

import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "outputs" / "tables" / "diffusion_profile.csv"


def simulate_diffusion(nodes: int = 21, steps: int = 80, alpha: float = 0.25) -> list[float]:
    """
    Simulate diffusion over a 1D line.

    alpha is a dimensionless stability parameter D*dt/dx^2.
    Keep alpha <= 0.5 for this simple explicit scheme.
    """
    if alpha > 0.5:
        raise ValueError("Explicit diffusion scheme requires alpha <= 0.5.")

    concentration = [0.0 for _ in range(nodes)]
    concentration[0] = 1.0

    for _ in range(steps):
        new = concentration[:]
        for i in range(1, nodes - 1):
            new[i] = concentration[i] + alpha * (
                concentration[i - 1] - 2 * concentration[i] + concentration[i + 1]
            )
        new[0] = 1.0
        new[-1] = new[-2]
        concentration = new

    return concentration


def main() -> None:
    profile = simulate_diffusion()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["node", "concentration"])
        for i, value in enumerate(profile):
            writer.writerow([i, f"{value:.6f}"])

    print(f"Wrote {OUTPUT}")


if __name__ == "__main__":
    main()
