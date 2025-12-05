#!/usr/bin/env python3
import os
import sys
import subprocess
from pathlib import Path

ROOT = Path(__file__).parent.resolve()
LOGS = ROOT / 'logs'
LOGS.mkdir(exist_ok=True)
LOG_FILE = LOGS / 'test_run.log'

def get_py_pip_versions():
    py = sys.executable
    try:
        pip_ver = subprocess.check_output([py, '-m', 'pip', '--version'], text=True).strip()
    except Exception:
        pip_ver = 'pip not found'
    return py, pip_ver

def run_tests():
    tests_dir = ROOT / 'tests'
    if not tests_dir.exists():
        return 1
    entries = sorted(tests_dir.glob('*.py'))
    with open(LOG_FILE, 'a', encoding='utf-8') as fh:
        fh.write('--- Test Run ---\n')
        py, pip_ver = get_py_pip_versions()
        fh.write(f'Python exec: {py}\n')
        fh.write(f'pip: {pip_ver}\n')
        for t in entries:
            fh.write(f'Running {t.name}\n')
            try:
                env = os.environ.copy()
                env['PYTHONPATH'] = str(ROOT)
                res = subprocess.run([py, str(t)], capture_output=True, text=True, timeout=60, env=env, cwd=str(ROOT))
                fh.write('--- STDOUT ---\n')
                fh.write(res.stdout + '\n')
                fh.write('--- STDERR ---\n')
                fh.write(res.stderr + '\n')
                fh.write(f'Exit code: {res.returncode}\n')
            except Exception as e:
                fh.write(f'Error running {t.name}: {e}\n')
    return 0

def append_readme():
    readme = ROOT / 'README.md'
    py, pip_ver = get_py_pip_versions()
    env_name = os.environ.get('VIRTUAL_ENV', '.venv')
    abs_path = str(ROOT)
    content = f"\nEnvironment: {env_name}\nPath: {abs_path}\nPython exec: {py}\n{pip_ver}\n"
    with open(readme, 'a', encoding='utf-8') as fh:
        fh.write(content)

def main():
    rc = run_tests()
    append_readme()
    print(f'Test run complete. Logs appended to {LOG_FILE}')
    return rc

if __name__ == '__main__':
    raise SystemExit(main())
