import os
import sys
import subprocess
from datetime import datetime

ROOT = os.path.abspath(os.path.dirname(__file__))
# Ensure project root is on sys.path so `import app` works for tests
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

VENV_PY = os.path.join(ROOT, '.venv', 'Scripts', 'python.exe') if os.name == 'nt' else os.path.join(ROOT, '.venv', 'bin', 'python')
LOG_DIR = os.path.join(ROOT, 'logs')
LOG_FILE = os.path.join(LOG_DIR, 'test_run.log')
TEST_DIR = os.path.join(ROOT, 'tests')

os.makedirs(LOG_DIR, exist_ok=True)

with open(LOG_FILE, 'a', encoding='utf-8') as log:
    start = datetime.utcnow().isoformat() + 'Z'
    log.write(f"=== Test run started: {start} ===\n")

    # Determine interpreter to use
    if os.path.exists(VENV_PY):
        py_exec = VENV_PY
    else:
        # fall back to current interpreter
        py_exec = sys.executable

    # Log environment details
    try:
        py_ver = subprocess.check_output([py_exec, '--version'], stderr=subprocess.STDOUT, text=True).strip()
    except Exception:
        py_ver = sys.version
    try:
        pip_ver = subprocess.check_output([py_exec, '-m', 'pip', '--version'], stderr=subprocess.STDOUT, text=True).strip()
    except Exception:
        pip_ver = 'pip not found'

    log.write(f"Interpreter: {py_exec}\n")
    log.write(f"{py_ver}\n")
    log.write(f"{pip_ver}\n\n")

    # Log the sys.path used for test runs
    log.write('sys.path used for tests:\n')
    for p in sys.path:
        log.write(f' - {p}\n')
    log.write('\n')

    # Run each test file
    if not os.path.isdir(TEST_DIR):
        log.write("No tests/ directory found.\n")
    else:
        for fname in sorted(os.listdir(TEST_DIR)):
            if not fname.endswith('.py'):
                continue
            fpath = os.path.join(TEST_DIR, fname)
            log.write(f"--- Running {fname} ---\n")
            try:
                env = os.environ.copy()
                env['PYTHONPATH'] = ROOT + os.pathsep + env.get('PYTHONPATH', '')
                proc = subprocess.run([py_exec, fpath], capture_output=True, text=True, timeout=300, env=env)
                log.write(proc.stdout + '\n')
                if proc.stderr:
                    log.write('STDERR:\n' + proc.stderr + '\n')
                log.write(f"Exit code: {proc.returncode}\n\n")
            except Exception as e:
                log.write(f"Failed to run {fname}: {e}\n\n")

    end = datetime.utcnow().isoformat() + 'Z'
    log.write(f"=== Test run finished: {end} ===\n\n")

# Append environment summary to README.md
readme = os.path.join(ROOT, 'README.md')
env_name = '.venv'
abs_path = ROOT
try:
    with open(readme, 'a', encoding='utf-8') as r:
        r.write('\n')
        r.write('## Environment snapshot\n')
        r.write(f'- Environment: {env_name}\n')
        r.write(f'- Path: {abs_path}\n')
        r.write(f'- Python: {py_ver}\n')
        r.write(f'- pip: {pip_ver}\n')
except Exception as e:
    print(f'Could not update README.md: {e}', file=sys.stderr)

print('Tests executed. See logs/test_run.log for details.')
