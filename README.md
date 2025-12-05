# Project environment & test runner

This workspace includes automated changes and helper scripts to update, reproduce, and test the Python environment.

Generated files and their purpose
- `requirements_backup.txt` — backup of your original `requirements.txt` (unchanged original pins).
- `requirements.txt` — updated and pinned, modern package versions for current Python.
- `report.json` — a simplified update report describing the packages that were changed and why.
- `Dockerfile` — reproducible container image that installs the pinned requirements and runs `auto_test.py`.
- `setup.sh` — helper for Linux/macOS to create a fresh `.venv` and install requirements.
- `run_test.sh` — helper script (Linux/macOS) that invokes `auto_test.py` inside `.venv`.
- `run_test.bat` — helper script for Windows that creates `.venv` and runs `auto_test.py`.
- `auto_test.py` — main automated runner: recreates `.venv`, installs dependencies, runs tests located under `tests/`, writes logs to `logs/test_run.log`, and appends environment info to this `README.md`.
- `auto_test.py` — main automated runner. Behavior changes:
   - By default it will reuse an existing `.venv` (no destructive operations).
   - Use `--recreate` to force deletion and recreation of `.venv` (e.g. for a clean run):
      ```bash
      python auto_test.py --recreate
      ```
   - The runner checks `requirements.txt` against installed packages and only runs `pip install -r requirements.txt` when the virtual environment is missing packages or pinned versions differ.
- `.gitignore` — excludes `.venv/`, `logs/` and common noise files.

How to reproduce the environment

1. Linux/macOS (recommended):
   ```bash
   ./setup.sh
   ./run_test.sh
   ```
   # setup.sh will not destroy an existing .venv by default — pass --recreate to force recreation
   ./setup.sh --recreate
   ./run_test.sh --recreate

2. Windows (PowerShell / cmd):
   ```powershell
   run_test.bat
   # to force recreation of .venv first: run_test.bat --recreate
   ```

3. Docker: build and run the container:
   ```bash
   docker build -t project-env .
   docker run --rm project-env
   ```

How to use `auto_test.py` (automatic detection and testing)

- `auto_test.py` will remove any existing `.venv`, create a new one, install dependencies from `requirements.txt`, run every `*.py` script under `tests/` and save test outputs and errors to `logs/test_run.log`.
- It will also append environment information (path, python/pip versions) to the end of this `README.md`.

Viewing logs

- Test run logs are located at `logs/test_run.log`. The runner appends new runs to the log.

---
Environment: .venv
Path: D:\vscoderprojects\v-JianzhangDong_25_12_05_case1\oswe-mini-secondary\v-JianzhangDong_25_12_05_case1\.venv
Python: Python 3.14.0
pip: pip 25.3 from D:\vscoderprojects\v-JianzhangDong_25_12_05_case1\oswe-mini-secondary\v-JianzhangDong_25_12_05_case1\.venv\Lib\site-packages\pip (python 3.14)
---

---
Environment: .venv
Path: D:\vscoderprojects\v-JianzhangDong_25_12_05_case1\oswe-mini-secondary\v-JianzhangDong_25_12_05_case1\.venv
Python: Python 3.14.0
pip: pip 25.3 from D:\vscoderprojects\v-JianzhangDong_25_12_05_case1\oswe-mini-secondary\v-JianzhangDong_25_12_05_case1\.venv\Lib\site-packages\pip (python 3.14)
---

---
Environment: .venv
Path: D:\vscoderprojects\v-JianzhangDong_25_12_05_case1\oswe-mini-secondary\v-JianzhangDong_25_12_05_case1\.venv
Python: Python 3.14.0
pip: pip 25.3 from D:\vscoderprojects\v-JianzhangDong_25_12_05_case1\oswe-mini-secondary\v-JianzhangDong_25_12_05_case1\.venv\Lib\site-packages\pip (python 3.14)
---

---
Environment: .venv
Path: D:\vscoderprojects\v-JianzhangDong_25_12_05_case1\oswe-mini-secondary\v-JianzhangDong_25_12_05_case1\.venv
Python: Python 3.14.0
pip: pip 25.3 from D:\vscoderprojects\v-JianzhangDong_25_12_05_case1\oswe-mini-secondary\v-JianzhangDong_25_12_05_case1\.venv\Lib\site-packages\pip (python 3.14)
---

---
Environment: .venv
Path: D:\vscoderprojects\v-JianzhangDong_25_12_05_case1\oswe-mini-secondary\v-JianzhangDong_25_12_05_case1\.venv
Python: Python 3.14.0
pip: pip 25.3 from D:\vscoderprojects\v-JianzhangDong_25_12_05_case1\oswe-mini-secondary\v-JianzhangDong_25_12_05_case1\.venv\Lib\site-packages\pip (python 3.14)
---

---
Environment: .venv
Path: D:\vscoderprojects\v-JianzhangDong_25_12_05_case1\oswe-mini-secondary\v-JianzhangDong_25_12_05_case1\.venv
Python: Python 3.14.0
pip: pip 25.3 from D:\vscoderprojects\v-JianzhangDong_25_12_05_case1\oswe-mini-secondary\v-JianzhangDong_25_12_05_case1\.venv\Lib\site-packages\pip (python 3.14)
---

---
Environment: .venv
Path: D:\vscoderprojects\v-JianzhangDong_25_12_05_case1\oswe-mini-secondary\v-JianzhangDong_25_12_05_case1\.venv
Python: Python 3.14.0
pip: pip 25.3 from D:\vscoderprojects\v-JianzhangDong_25_12_05_case1\oswe-mini-secondary\v-JianzhangDong_25_12_05_case1\.venv\Lib\site-packages\pip (python 3.14)
---
