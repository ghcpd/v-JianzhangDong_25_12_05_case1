@echo off
REM Test runner script for Windows

echo ==================================================
echo Running Test Suite (Windows)
echo ==================================================

REM Check if virtual environment exists
if not exist ".venv" (
    echo Error: Virtual environment .venv not found.
    echo Please run setup.bat first.
    exit /b 1
)

REM Activate virtual environment
call .venv\Scripts\activate.bat

REM Create logs directory if it doesn't exist
if not exist "logs" mkdir logs

REM Run tests
echo Running all test files...
python -m pytest tests/ -v --tb=short > logs\test_run.log 2>&1

REM Print summary
echo.
echo ==================================================
echo Test run completed!
echo Check logs\test_run.log for detailed results.
echo ==================================================
