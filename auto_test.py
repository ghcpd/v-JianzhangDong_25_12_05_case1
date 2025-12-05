import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent.resolve()
VENV = ROOT / '.venv'
LOGS = ROOT / 'logs'
LOGS.mkdir(exist_ok=True)
LOGFILE = LOGS / 'test_run.log'

def run(cmd, **kwargs):
    print('RUN:', ' '.join(cmd))
    return subprocess.check_call(cmd, **kwargs)

def recreate_venv():
    if VENV.exists():
        print('.venv exists - removing to create a clean environment')
        shutil.rmtree(VENV)
    print('Creating venv at', VENV)
    run([sys.executable, '-m', 'venv', str(VENV)])

def install_requirements():
    python = VENV / ('Scripts' if os.name == 'nt' else 'bin') / 'python'
    run([str(python), '-m', 'pip', 'install', '--upgrade', 'pip', 'setuptools', 'wheel'])
    run([str(python), '-m', 'pip', 'install', '-r', str(ROOT / 'requirements.txt')])

def run_tests():
    python = VENV / ('Scripts' if os.name == 'nt' else 'bin') / 'python'
    tests = list((ROOT / 'tests').glob('*.py'))
    with open(LOGFILE, 'w', encoding='utf-8') as fh:
        for t in tests:
            fh.write(f'Executing {t}\n')
            fh.flush()
            env = os.environ.copy()
            env['PYTHONPATH'] = str(ROOT)
            p = subprocess.run([str(python), str(t)], capture_output=True, text=True, env=env)
            outfile = ROOT/ 'logs' / (t.name + '.log')
            with open(outfile, 'w', encoding='utf-8') as ofh:
                ofh.write(p.stdout)
                ofh.write(p.stderr)
            fh.write(f'Exit code: {p.returncode}\n')
            fh.write(f'Log file: {outfile}\n\n')

def append_readme():
    py = str(VENV / ('Scripts' if os.name == 'nt' else 'bin') / 'python')
    py_ver = subprocess.check_output([py, '--version'], text=True).strip()
    pip_ver = subprocess.check_output([py, '-m', 'pip', '--version'], text=True).strip()
    info = f"\nEnvironment: .venv\nPath: {VENV}\n{py_ver}\n{pip_ver}\n"
    with open(ROOT / 'README.md', 'a', encoding='utf-8') as fh:
        fh.write(info)

def main():
    recreate_venv()
    install_requirements()
    run_tests()
    append_readme()
    print('All done. Logs in', LOGFILE)

if __name__ == '__main__':
    main()
