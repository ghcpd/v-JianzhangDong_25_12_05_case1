#!/usr/bin/env python
"""
Auto Test Script
================
Automatically detects Python environment and runs all tests from the tests/ directory.
Logs all output to logs/test_run.log
"""

import os
import sys
import subprocess
import platform
from pathlib import Path
from datetime import datetime

def get_venv_path():
    """Detect if running in a virtual environment and return its path."""
    if hasattr(sys, 'real_prefix'):
        return sys.real_prefix
    if hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix:
        return sys.prefix
    return None

def get_python_info():
    """Get Python and pip version information."""
    python_version = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
    
    try:
        import pip
        pip_version = pip.__version__
    except ImportError:
        pip_version = "Unknown"
    
    return python_version, pip_version

def get_environment_details():
    """Gather environment details."""
    venv_path = get_venv_path()
    python_version, pip_version = get_python_info()
    
    details = {
        "timestamp": datetime.now().isoformat(),
        "platform": platform.platform(),
        "python_executable": sys.executable,
        "python_version": python_version,
        "pip_version": pip_version,
        "virtual_environment": venv_path if venv_path else "System Python",
        "working_directory": os.getcwd(),
    }
    
    return details

def ensure_logs_directory():
    """Create logs directory if it doesn't exist."""
    logs_dir = Path("logs")
    logs_dir.mkdir(exist_ok=True)
    return logs_dir

def find_test_files():
    """Find all test files in the tests/ directory."""
    tests_dir = Path("tests")
    if not tests_dir.exists():
        print("Error: tests/ directory not found!")
        return []
    
    test_files = sorted(tests_dir.glob("*.py"))
    return [f for f in test_files if f.name != "__init__.py"]

def run_tests(test_files, log_file):
    """Run all test files directly and log output."""
    log_file.write("=" * 70 + "\n")
    log_file.write("AUTOMATIC TEST RUNNER\n")
    log_file.write("=" * 70 + "\n\n")
    
    # Write environment details
    details = get_environment_details()
    log_file.write("ENVIRONMENT INFORMATION:\n")
    log_file.write("-" * 70 + "\n")
    for key, value in details.items():
        log_file.write(f"{key:.<40} {value}\n")
    log_file.write("\n")
    
    log_file.write("TEST EXECUTION:\n")
    log_file.write("-" * 70 + "\n\n")
    
    if not test_files:
        log_file.write("No test files found in tests/ directory.\n")
        print("No test files found in tests/ directory.")
        return False
    
    print(f"\nFound {len(test_files)} test file(s):")
    for test_file in test_files:
        print(f"  - {test_file}")
    
    all_passed = True
    
    for test_file in test_files:
        log_file.write(f"\n{'='*70}\n")
        log_file.write(f"Running: {test_file.name}\n")
        log_file.write(f"{'='*70}\n\n")
        
        print(f"\nRunning {test_file.name}...")
        
        try:
            # Run test file with project root in PYTHONPATH
            env = os.environ.copy()
            project_root = os.getcwd()
            if 'PYTHONPATH' in env:
                env['PYTHONPATH'] = f"{project_root}{os.pathsep}{env['PYTHONPATH']}"
            else:
                env['PYTHONPATH'] = project_root
            
            result = subprocess.run(
                [sys.executable, str(test_file)],
                capture_output=True,
                text=True,
                timeout=60,
                env=env
            )
        except subprocess.TimeoutExpired:
            log_file.write(f"ERROR: Test timed out after 60 seconds\n")
            print(f"  ERROR: Test timed out")
            all_passed = False
            continue
        except Exception as exec_error:
            log_file.write(f"ERROR: Failed to run test: {exec_error}\n")
            print(f"  ERROR: Failed to run test")
            all_passed = False
            continue
        
        # Write output
        if result.stdout:
            log_file.write("STDOUT:\n")
            log_file.write(result.stdout)
            log_file.write("\n")
        
        if result.stderr:
            log_file.write("STDERR:\n")
            log_file.write(result.stderr)
            log_file.write("\n")
        
        if result.returncode == 0:
            log_file.write(f"Status: PASSED\n")
            print(f"  ✓ PASSED")
        else:
            log_file.write(f"Status: FAILED (exit code: {result.returncode})\n")
            print(f"  ✗ FAILED")
            all_passed = False
    
    # Write summary
    log_file.write(f"\n{'='*70}\n")
    log_file.write("TEST SUMMARY\n")
    log_file.write(f"{'='*70}\n")
    log_file.write(f"Total tests: {len(test_files)}\n")
    log_file.write(f"Status: {'ALL PASSED' if all_passed else 'SOME FAILED'}\n")
    log_file.write(f"Timestamp: {datetime.now().isoformat()}\n")
    
    return all_passed

def main():
    """Main entry point."""
    print("\n" + "=" * 70)
    print("AUTOMATIC TEST RUNNER FOR PYTHON PROJECT")
    print("=" * 70)
    
    # Get environment info
    details = get_environment_details()
    print(f"\nPython: {details['python_version']}")
    print(f"Pip: {details['pip_version']}")
    print(f"Executable: {details['python_executable']}")
    if details['virtual_environment'] != "System Python":
        print(f"Virtual Environment: {details['virtual_environment']}")
    
    # Ensure logs directory exists
    logs_dir = ensure_logs_directory()
    log_file_path = logs_dir / "test_run.log"
    
    # Find test files
    test_files = find_test_files()
    
    # Run tests with logging
    try:
        with open(log_file_path, "w", encoding="utf-8", errors="replace") as log_file:
            all_passed = run_tests(test_files, log_file)
    except Exception as e:
        print(f"Error writing to log file: {e}")
        all_passed = False
    
    # Print completion message
    print(f"\n{'=' * 70}")
    print(f"Log file: {log_file_path.absolute()}")
    print(f"{'=' * 70}\n")
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())
