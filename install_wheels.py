#!/usr/bin/env python3
"""Attempt to install wheel-compatible versions for Python 3.14 on Windows.
This script tries a prioritized list of versions per package and installs the first that pip accepts as a wheel.
"""
import subprocess
import sys

PY = sys.executable

candidates = {
    'numpy': ['2.3.5', '2.2.6', '1.26.4', '1.25.2', '1.24.4'],
    'pandas': ['2.3.3', '2.2.6', '2.2.3', '2.1.4'],
    'matplotlib': ['3.7.3', '3.5.3', '3.4.3'],
    'requests': ['2.31.0'],
    'pyyaml': ['6.0'],
    'regex': ['2023.8.8', '2022.10.31'],
    'tqdm': ['4.65.0'],
    'lxml': ['4.9.3'],
    'typing_extensions': ['4.9.0']
}

selected = {}

for pkg, versions in candidates.items():
    for v in versions:
        try:
            print(f'Trying {pkg}=={v}...')
            subprocess.check_call([PY, '-m', 'pip', 'install', '--prefer-binary', f'{pkg}=={v}'])
            selected[pkg] = v
            break
        except subprocess.CalledProcessError:
            print(f'{pkg}=={v} not available as wheel; trying next')
            continue

print('\nSelected versions:')
for k, v in selected.items():
    print(f'{k}=={v}')

print('\nUpdating requirements.txt with selected versions...')
with open('requirements.txt', 'w', encoding='utf-8') as fh:
    for k in candidates.keys():
        if k in selected:
            fh.write(f'{k}=={selected[k]}\n')
        else:
            fh.write(f'{k}\n')

print('Done')
