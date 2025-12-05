#!/usr/bin/env bash
set -euo pipefail
if [ -d ".venv" ]; then
  source .venv/bin/activate
else
  echo ".venv not found. Run setup.sh first." >&2
  exit 1
fi
python -m auto_test
