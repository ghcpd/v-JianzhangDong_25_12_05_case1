@echo off
IF NOT EXIST .venv\Scripts\python.exe (
  echo .venv not found. Run setup or create a virtual environment first.
  exit /b 1
)
setlocal
set LOGDIR=logs
if not exist %LOGDIR% mkdir %LOGDIR%
set PYTHONPATH=%CD%
echo Running tests > %LOGDIR%\test_run.log
for %%f in (tests\*.py) do (
  echo Running %%f >> %LOGDIR%\test_run.log
  .venv\Scripts\python.exe %%f >> %LOGDIR%\%%~nxf.log 2>&1
  echo Exit code: %%errorlevel%% >> %LOGDIR%\test_run.log
)
endlocal

echo Done. Logs in %LOGDIR%\test_run.log and %LOGDIR%\*.log
