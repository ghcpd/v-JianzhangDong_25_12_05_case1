#!/usr/bin/env bash
set -euo pipefail

# Create a fresh virtual environment under .venv and install requirements
# Usage: ./setup.sh [--recreate]
RECREATE=0
if [ "${1:-}" = "--recreate" ]; then
  RECREATE=1
fi

if [ -d ".venv" ]; then
  if [ "$RECREATE" -eq 1 ]; then
    echo "Removing existing .venv/ (user requested --recreate)"
    rm -rf .venv
  else
    echo ".venv/ already exists — skipping recreation. Use --recreate to force recreate."
    exit 0
  fi
fi

python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip setuptools wheel
pip install -r requirements.txt

echo "Environment ready. Use './run_test.sh' to run tests or run 'python auto_test.py'."
