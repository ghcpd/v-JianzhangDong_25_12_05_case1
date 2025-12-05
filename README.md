# Environment and Testing Helper Files

This project contains generated files to help reproduce and test the environment.

Generated files:

- `requirements_backup.txt` — backup of the original pinned requirements.
- `requirements.txt` — updated pinned dependencies compatible with Python 3.14.
- `report.json` — a short report describing dependency updates and reasons.
- `Dockerfile` — containerized environment that installs `requirements.txt` and runs tests.
- `setup.sh` — script for Linux/macOS to build a `.venv` and install dependencies.
- `run_test.sh` / `run_test.bat` — scripts to execute test scripts under the `.venv` and capture logs in `logs/test_run.log`.
- `auto_test.py` — Python tool to create a fresh `.venv`, install dependencies, run all `tests/*.py`, log results to `logs/test_run.log`, and append environment metadata to this README.
- `.gitignore` — updated to ignore `.venv/` and common artifacts.

How to use:

1. Create environment
   - Linux/macOS: `bash setup.sh`
   - Windows: `python -m venv .venv` then `.venv\Scripts\python -m pip install -r requirements.txt`

2. Run tests
   - Linux/macOS: `bash run_test.sh`
   - Windows: `run_test.bat`

3. Automated full run (recreates .venv):
   - `python auto_test.py`

Logs: see `logs/test_run.log` for captured output of each test script.
