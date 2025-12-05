@echo off
REM Windows runner — reuse .venv if present and run auto_test.py.
REM To force recreate, call: run_test.bat --recreate
IF "%1"=="--recreate" (
  IF EXIST .venv (
    echo Removing existing .venv
    rmdir /s /q .venv
  )
)
IF NOT EXIST .venv (
  python -m venv .venv
  .venv\Scripts\activate
  python -m pip install --upgrade pip setuptools wheel
  python -m pip install -r requirements.txt
)
python auto_test.py %*
