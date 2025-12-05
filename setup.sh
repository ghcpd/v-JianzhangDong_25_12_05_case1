#!/usr/bin/env bash
set -euo pipefail
# setup script for Linux/macOS
python3 -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade pip setuptools wheel
pip install --no-cache-dir -r requirements.txt

echo "Environment setup complete. Activate with: source .venv/bin/activate"