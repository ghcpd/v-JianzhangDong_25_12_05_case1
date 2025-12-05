#!/usr/bin/env bash
set -euo pipefail

if [ -d ".venv" ]; then
  source .venv/bin/activate
else
  echo ".venv not found. Run setup.sh first to create a virtual environment." >&2
  exit 1
fi

mkdir -p logs
export PYTHONPATH="$(pwd)"
for t in tests/*.py; do
  echo "Running $t"
  python "$t" > "logs/$(basename $t).log" 2>&1
  echo "Running $t" >> logs/test_run.log
  echo "Exit code: $?" >> logs/test_run.log
done

echo "Test logs written to logs/test_run.log and logs/*.log"
