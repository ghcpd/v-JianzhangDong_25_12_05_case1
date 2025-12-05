# Dependency Maintenance & Environment Setup

## Generated files (overview) ✅

- `requirements_backup.txt` — Original requirements saved as a backup.
- `requirements.txt` — Updated, pinned, and secure dependency versions.
- `report.json` — Simplified report listing packages updated and reasons.
- `Dockerfile` — Reproducible Docker image based on Python 3.14.
- `setup.sh` — Setup script for Linux/macOS to create `.venv` and install dependencies.
- `run_test.sh` / `run_test.bat` — Cross-platform scripts to run the automated test runner.
- `auto_test.py` — Script that runs all `tests/*.py` using the `.venv` interpreter and writes results to `logs/test_run.log`.
- `.gitignore` — Ensures `.venv/`, `logs/`, and backup files are not committed.
- `logs/` — Test output logs will be written here after running `auto_test.py`.

---

## Setup instructions (Linux/macOS & Windows) ⚙️

1. Create the environment (Linux/macOS):
   - bash: `./setup.sh` or run manually: `python3 -m venv .venv; source .venv/bin/activate; pip install -r requirements.txt`

2. Create the environment (Windows PowerShell):
   - PowerShell: `python -m venv .venv; .\.venv\Scripts\Activate.ps1; python -m pip install -r requirements.txt`

3. Docker (optional):
   - Build: `docker build -t project-env:latest .`
   - Run: `docker run -it --rm -v $(pwd):/workspace project-env:latest`

---

## Running tests 🧪

- Linux/macOS: `./run_test.sh`
- Windows: `run_test.bat`
- The tests will be executed using the interpreter inside `.venv` and write results to `logs/test_run.log`.

---

## Using `auto_test.py` 🔧

- `auto_test.py` automatically detects the environment `.venv` and executes each `*.py` file in `tests/`.
- It appends a brief environment snapshot (name, path, Python/pip versions) to this `README.md` after each run.

---

## Logs & Troubleshooting 📝

- Check `logs/test_run.log` for detailed outputs from test runs.
- Ensure your system allows running PowerShell scripts and activating virtual environments.
- If dependency installation fails, inspect the output of `pip` and consider running `python -m pip install --upgrade pip setuptools wheel` inside `.venv` and re-running install.

---

If you need changes to the pinned versions or to add CI integration, tell me which target platform to prioritize. 

## Environment snapshot
- Environment: .venv
- Path: D:\projects\v-JianzhangDong_25_12_05_case1\oswe-mini-m22a2s300\v-JianzhangDong_25_12_05_case1
- Python: Python 3.14.0
- pip: pip 25.3 from D:\projects\v-JianzhangDong_25_12_05_case1\oswe-mini-m22a2s300\v-JianzhangDong_25_12_05_case1\.venv\Lib\site-packages\pip (python 3.14)

## Environment snapshot
- Environment: .venv
- Path: D:\projects\v-JianzhangDong_25_12_05_case1\oswe-mini-m22a2s300\v-JianzhangDong_25_12_05_case1
- Python: Python 3.14.0
- pip: pip 25.3 from D:\projects\v-JianzhangDong_25_12_05_case1\oswe-mini-m22a2s300\v-JianzhangDong_25_12_05_case1\.venv\Lib\site-packages\pip (python 3.14)

## Environment snapshot
- Environment: .venv
- Path: D:\projects\v-JianzhangDong_25_12_05_case1\oswe-mini-m22a2s300\v-JianzhangDong_25_12_05_case1
- Python: Python 3.14.0
- pip: pip 25.3 from D:\projects\v-JianzhangDong_25_12_05_case1\oswe-mini-m22a2s300\v-JianzhangDong_25_12_05_case1\.venv\Lib\site-packages\pip (python 3.14)

## Environment snapshot
- Environment: .venv
- Path: D:\projects\v-JianzhangDong_25_12_05_case1\oswe-mini-m22a2s300\v-JianzhangDong_25_12_05_case1
- Python: Python 3.14.0
- pip: pip 25.3 from D:\projects\v-JianzhangDong_25_12_05_case1\oswe-mini-m22a2s300\v-JianzhangDong_25_12_05_case1\.venv\Lib\site-packages\pip (python 3.14)

## Environment snapshot
- Environment: .venv
- Path: D:\projects\v-JianzhangDong_25_12_05_case1\oswe-mini-m22a2s300\v-JianzhangDong_25_12_05_case1
- Python: Python 3.14.0
- pip: pip 25.3 from D:\projects\v-JianzhangDong_25_12_05_case1\oswe-mini-m22a2s300\v-JianzhangDong_25_12_05_case1\.venv\Lib\site-packages\pip (python 3.14)
