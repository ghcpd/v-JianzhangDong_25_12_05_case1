#!/usr/bin/env bash
set -euo pipefail
# Run tests (Linux/macOS)
if [ -d ".venv" ]; then
  . .venv/bin/activate
else
  echo "No .venv found. Run setup.sh first to create environment.";
  exit 1
fi
python auto_test.py
