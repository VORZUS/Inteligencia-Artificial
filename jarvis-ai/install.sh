#!/bin/bash
echo "========================================"
echo "   JARVIS AI - Installer for Linux/Mac"
echo "========================================"
echo ""

echo "[1/3] Checking Python..."
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python not found"
    echo "Install from: https://www.python.org/downloads/"
    exit 1
fi
python3 --version
echo "OK - Python detected"

echo ""
echo "[2/3] Creating virtual environment..."
python3 -m venv venv
if [ $? -ne 0 ]; then
    echo "ERROR: Could not create virtual environment"
    exit 1
fi
echo "OK - Virtual environment created"

echo ""
echo "[3/3] Installing dependencies..."
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi
echo "OK - Dependencies installed"

echo ""
echo "========================================"
echo "   Installation complete!"
echo "========================================"
echo ""
echo "To run JARVIS:"
echo ""
echo "  Console Mode:"
echo "    source venv/bin/activate"
echo "    python jarvis.py"
echo ""
echo "  GUI Mode:"
echo "    source venv/bin/activate"
echo "    python jarvis_gui.py"
echo ""
echo "  Voice Mode:"
echo "    source venv/bin/activate"
echo "    python jarvis.py --voice"
echo ""
