#!/usr/bin/env python3
"""Run default Python workflows."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = [
    ROOT / "python" / "material_screening.py",
    ROOT / "python" / "stress_strain_model.py",
    ROOT / "python" / "diffusion_model.py",
    ROOT / "python" / "lifecycle_materials_model.py",
    ROOT / "python" / "corrosion_risk_model.py",
]


def main() -> None:
    for script in SCRIPTS:
        print(f"\nRunning {script.relative_to(ROOT)}")
        subprocess.run([sys.executable, str(script)], check=True)


if __name__ == "__main__":
    main()
