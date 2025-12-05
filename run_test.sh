#!/bin/bash

# Test runner script for Linux/macOS

set -e

echo "=================================================="
echo "Running Test Suite (Linux/macOS)"
echo "=================================================="

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "Error: Virtual environment .venv not found."
    echo "Please run setup.sh first."
    exit 1
fi

# Activate virtual environment
source .venv/bin/activate

# Create logs directory if it doesn't exist
mkdir -p logs

# Run tests
echo "Running all test files..."
python -m pytest tests/ -v --tb=short 2>&1 | tee logs/test_run.log

# Print summary
echo ""
echo "=================================================="
echo "Test run completed!"
echo "Check logs/test_run.log for detailed results."
echo "=================================================="
