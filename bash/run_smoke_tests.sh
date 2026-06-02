#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

echo "Running Python workflows..."
python3 python/run_all.py

if command -v Rscript >/dev/null 2>&1; then
  echo "Running R workflows..."
  Rscript r/materials_property_summary.R
  Rscript r/degradation_trends.R
  Rscript r/lifecycle_comparison.R
else
  echo "Skipping R workflows: Rscript not found."
fi

if command -v julia >/dev/null 2>&1; then
  echo "Running Julia workflows..."
  julia julia/diffusion_simulation.jl
  julia julia/structure_property_model.jl
else
  echo "Skipping Julia workflows: julia not found."
fi

if command -v gcc >/dev/null 2>&1; then
  echo "Compiling C example..."
  gcc c/stress_strain.c -o outputs/tables/stress_strain_c.out
  ./outputs/tables/stress_strain_c.out > outputs/tables/c_stress_strain_output.csv
else
  echo "Skipping C example: gcc not found."
fi

if command -v g++ >/dev/null 2>&1; then
  echo "Compiling C++ example..."
  g++ cpp/material_selection.cpp -o outputs/tables/material_selection_cpp.out
  ./outputs/tables/material_selection_cpp.out > outputs/tables/cpp_material_selection_output.csv
else
  echo "Skipping C++ example: g++ not found."
fi

if command -v gfortran >/dev/null 2>&1; then
  echo "Compiling Fortran example..."
  gfortran fortran/diffusion_step.f90 -o outputs/tables/diffusion_fortran.out
  ./outputs/tables/diffusion_fortran.out > outputs/tables/fortran_diffusion_output.txt
else
  echo "Skipping Fortran example: gfortran not found."
fi

if command -v go >/dev/null 2>&1; then
  echo "Running Go example..."
  go run go/materials_score.go > outputs/tables/go_materials_score.csv
else
  echo "Skipping Go example: go not found."
fi

if command -v rustc >/dev/null 2>&1; then
  echo "Compiling Rust example..."
  rustc rust/materials_score.rs -o outputs/tables/materials_score_rust.out
  ./outputs/tables/materials_score_rust.out > outputs/tables/rust_materials_score.csv
else
  echo "Skipping Rust example: rustc not found."
fi

if command -v octave >/dev/null 2>&1; then
  echo "Running Octave/MATLAB-compatible example..."
  octave --quiet matlab/phase_diagram_demo.m > outputs/tables/octave_phase_diagram_output.csv
else
  echo "Skipping Octave example: octave not found."
fi

echo "Smoke tests completed."
