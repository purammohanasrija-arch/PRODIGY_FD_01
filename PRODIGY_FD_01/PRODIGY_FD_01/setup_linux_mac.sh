#!/bin/bash
# PRODIGY_FD_01 - Mac/Linux Setup Script
# Run this script to set up the project

echo ""
echo "========================================"
echo "PRODIGY_FD_01 - Setup for Mac/Linux"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3 from https://www.python.org/"
    exit 1
fi

echo "[1/5] Checking Python installation..."
python3 --version

# Create virtual environment
echo ""
echo "[2/5] Creating virtual environment..."
if [ -d "venv" ]; then
    echo "Virtual environment already exists"
else
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "ERROR: Failed to create virtual environment"
        exit 1
    fi
fi

# Activate virtual environment
echo ""
echo "[3/5] Activating virtual environment..."
source venv/bin/activate
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to activate virtual environment"
    exit 1
fi

# Upgrade pip
echo ""
echo "[4/5] Upgrading pip..."
python -m pip install --upgrade pip -q

# Install dependencies
echo ""
echo "[5/5] Installing dependencies..."
pip install -r requirements.txt -q
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi

# Create instance directory
if [ ! -d "instance" ]; then
    echo "Creating instance directory..."
    mkdir instance
fi

echo ""
echo "========================================"
echo "SETUP COMPLETE!"
echo "========================================"
echo ""
echo "To start the application, run:"
echo "  python app.py"
echo ""
echo "Then open in browser: http://localhost:5000"
echo ""
