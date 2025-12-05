@echo off
REM Run tests (Windows)
IF NOT EXIST .venv\Scripts\python.exe (
  echo No .venv found. Run setup in PowerShell: python -m venv .venv & .venv\Scripts\Activate.ps1 & python -m pip install -r requirements.txt
  exit /b 1
)
.venv\Scripts\python.exe auto_test.py
