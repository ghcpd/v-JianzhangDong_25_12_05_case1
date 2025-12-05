#!/usr/bin/env bash
set -euo pipefail

if [ ! -d ".venv" ]; then
  echo ".venv not found — creating one with setup.sh"
  ./setup.sh
fi

source .venv/bin/activate
python auto_test.py "$@"
