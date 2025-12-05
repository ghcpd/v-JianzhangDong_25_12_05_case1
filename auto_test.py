#!/usr/bin/env python3
import subprocess
import sys
import os
import shutil
from pathlib import Path

ROOT = Path(__file__).parent.resolve()
VENV_DIR = ROOT / ".venv"
LOG_DIR = ROOT / "logs"
LOG_FILE = LOG_DIR / "test_run.log"
REQ_FILE = ROOT / "requirements.txt"
TEST_DIR = ROOT / "tests"


def log(msg: str):
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(msg + "\n")
    print(msg)


def remove_venv():
    if VENV_DIR.exists():
        log(f"Removing existing virtual environment at {VENV_DIR}")
        shutil.rmtree(VENV_DIR)


def create_venv():
    log("Creating virtual environment .venv...")
    subprocess.run([sys.executable, "-m", "venv", str(VENV_DIR)], check=True)


def get_venv_python():
    if os.name == "nt":
        return VENV_DIR / "Scripts" / "python.exe"
    return VENV_DIR / "bin" / "python"


def run_pip_install(python_exe):
    log("Upgrading pip, setuptools and wheel in .venv...")
    try:
        subprocess.run([str(python_exe), "-m", "pip", "install", "--upgrade", "pip", "setuptools", "wheel"], check=True)
        # Only install dependencies if requirements.txt exists and the environment needs them
        if REQ_FILE.exists():
            # check whether all pinned packages are already installed
            try:
                freeze = subprocess.check_output([str(python_exe), "-m", "pip", "freeze"], text=True)
                installed = {line.split("==")[0].lower(): line.split("==")[1] for line in freeze.splitlines() if "==" in line}
            except Exception:
                installed = {}

            needs_install = False
            with open(REQ_FILE, "r", encoding="utf-8") as f:
                reqs = [l.strip() for l in f if l.strip() and not l.strip().startswith("#")]

            for r in reqs:
                if "==" in r:
                    pkg, ver = r.split("==", 1)
                    if installed.get(pkg.lower()) != ver:
                        needs_install = True
                        break
                else:
                    # if not pinned, safest to perform install
                    needs_install = True
                    break

            if needs_install:
                log(f"Installing dependencies from {REQ_FILE} ...")
                subprocess.run([str(python_exe), "-m", "pip", "install", "-r", str(REQ_FILE)], check=True)
            else:
                log("All required dependencies already present in the virtual environment — skipping pip install.")
        else:
            log("No requirements.txt found to install.")
    except subprocess.CalledProcessError as e:
        log(f"pip install failed: {e}")


def run_tests(python_exe):
    log("Starting test run...")
    if not TEST_DIR.exists():
        log("No tests/ directory present, nothing to run.")
        return

    test_files = sorted(TEST_DIR.glob("*.py"))
    if not test_files:
        log("No tests found under tests/ — nothing to run.")
        return

    for t in test_files:
        log(f"--- Running {t.name} ---")
        try:
            # Run the test script with runpy so imports resolve against the project root
            # ensure project root is available on sys.path when running tests
            cmd = [
                str(python_exe),
                "-c",
                (
                    "import sys, runpy, os; "
                    f"sys.path.insert(0, r'{ROOT}'); "
                    f"runpy.run_path('tests/{t.name}', run_name='__main__')"
                ),
            ]
            completed = subprocess.run(cmd, capture_output=True, text=True, check=False, cwd=str(ROOT))
            log(f"exit_code={completed.returncode}")
            if completed.stdout:
                log("STDOUT:\n" + completed.stdout)
            if completed.stderr:
                log("STDERR:\n" + completed.stderr)
        except Exception as e:
            log(f"Failed to run {t.name}: {e}")


def append_readme(python_exe):
    venv_abs = str(VENV_DIR.resolve())
    try:
        py_version = subprocess.check_output([str(python_exe), "--version"], text=True).strip()
    except Exception:
        py_version = "unknown"
    try:
        pip_version = subprocess.check_output([str(python_exe), "-m", "pip", "--version"], text=True).strip()
    except Exception:
        pip_version = "unknown"

    readme = ROOT / "README.md"
    lines = ["\n---", f"Environment: .venv", f"Path: {venv_abs}", f"Python: {py_version}", f"pip: {pip_version}", "---\n"]
    with open(readme, "a", encoding="utf-8") as f:
        f.write("\n".join(lines))
    log("Appended environment summary to README.md")


def main():
    # ensure logs file exists and write header
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    with open(LOG_FILE, "a", encoding="utf-8") as lf:
        lf.write("=== Test run started ===\n")

    # Default behaviour: reuse .venv if present. Pass --recreate to force removal
    recreate = "--recreate" in sys.argv
    if recreate:
        log("--recreate provided: removing existing .venv before creating a new one")
        remove_venv()

    if not VENV_DIR.exists():
        try:
            create_venv()
        except Exception as e:
            log(f"Failed to create virtual env: {e}")
            return
    else:
        log(f"Using existing virtual environment at {VENV_DIR} (use --recreate to force new env)")

    python_exe = get_venv_python()
    # pip install; tolerate errors but log them
    run_pip_install(python_exe)
    run_tests(python_exe)
    append_readme(python_exe)
    log("Test run complete — see logs/test_run.log for full details.")


if __name__ == '__main__':
    main()
