#!/bin/bash

# Setup script for Linux/macOS

set -e

echo "=================================================="
echo "Environment Setup Script for Python Project"
echo "=================================================="

# Check Python version
PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
PIP_VERSION=$(python3 -m pip --version 2>&1 | awk '{print $2}')

echo "Detected Python version: $PYTHON_VERSION"
echo "Detected pip version: $PIP_VERSION"

# Create virtual environment
if [ -d ".venv" ]; then
    echo "Removing existing .venv directory..."
    rm -rf .venv
fi

echo "Creating virtual environment..."
python3 -m venv .venv

# Activate virtual environment
echo "Activating virtual environment..."
source .venv/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip setuptools wheel

# Install requirements
echo "Installing dependencies from requirements.txt..."
pip install -r requirements.txt

echo "=================================================="
echo "Environment setup completed successfully!"
echo "Virtual environment location: $(pwd)/.venv"
echo "To activate: source .venv/bin/activate"
echo "To deactivate: deactivate"
echo "=================================================="
