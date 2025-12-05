@echo off
IF NOT EXIST ".venv\Scripts\activate" (
  echo .venv not found. Run setup.sh (or use python -m venv .venv) first.
  exit /b 1
)
call .venv\Scripts\activate
python -m auto_test
