#!/bin/bash
# Full pipeline for kidney allocation experiments (COMPOSITE ONLY)
# Run from project root: ./run_full_pipeline.sh

set -e

echo "======================================"
echo "Kidney Allocation Policy Pipeline (Composite Only)"
echo "======================================"
echo ""

# Resolve script path
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
export PYTHONPATH="${SCRIPT_DIR}:${PYTHONPATH}"

# -------------------------------------------------------------
# Virtual environment
# -------------------------------------------------------------
if [ ! -d ".venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv .venv
fi

echo "Activating virtual environment..."
source .venv/bin/activate

echo "Installing dependencies..."
pip install -q -r requirements.txt

# -------------------------------------------------------------
# Ensure data exists
# -------------------------------------------------------------
if [ ! -f "data/patients.csv" ]; then
    echo "ERROR: data/patients.csv not found!"
    exit 1
fi

if [ ! -f "data/donors.csv" ]; then
    echo "ERROR: data/donors.csv not found!"
    exit 1
fi

# -------------------------------------------------------------
# STEP 1: Create composite fairness groups
# -------------------------------------------------------------
echo ""
echo "======================================"
echo "STEP 1: Creating composite groups (Ethnicity + Sex + Distance)"
echo "======================================"

python scripts/add_composite_groups.py \
  --patients_in data/patients.csv \
  --patients_out data/patients_with_composite.csv \
  --columns Ethnicity Sex DistancetoCenterMiles \
  --separator _

echo "Saved: data/patients_with_composite.csv"
echo ""

# -------------------------------------------------------------
# STEP 2: Run fairness sweep on composite groups
# -------------------------------------------------------------
echo "======================================"
echo "STEP 2: Running sweep using COMPOSITE group"
echo "======================================"

python scripts/run_sweep.py \
  --patients data/patients_with_composite.csv \
  --donors data/donors.csv \
  --sample_patients None \
  --sample_donors None \
  --alphas 0.25 0.5 0.75 \
  --etas 0 1.0 \
  --group_col Ethnicity_Sex_DistancetoCenterMiles

mv data/summary.csv data/summary_composite.csv
echo "Saved: data/summary_composite.csv"
echo ""

# -------------------------------------------------------------
# STEP 3: Generate plots for composite fairness
# -------------------------------------------------------------
echo "======================================"
echo "STEP 3: Generating plots (Composite)"
echo "======================================"

python scripts/generate_plots.py \
  --summary data/summary_composite.csv \
  --outdir figures/composite

echo ""
echo "======================================"
echo "Pipeline Complete!"
echo "======================================"
echo ""
echo "Results:"
echo "  - data/summary_composite.csv"
echo "  - figures/composite/*"
echo ""
