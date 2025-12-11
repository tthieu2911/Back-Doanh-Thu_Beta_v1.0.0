#!/usr/bin/env bash
# Local helper to build the GUI executable with PyInstaller (use on Windows via WSL or adapt to PowerShell)
set -euo pipefail

echo "Installing build dependencies..."
python -m pip install --upgrade pip
python -m pip install pyinstaller

echo "Building GUI executable..."
pyinstaller --onefile --name BackDoanhThuGUI gui/app.py

echo "Built: dist/BackDoanhThuGUI" 
