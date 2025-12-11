#!/usr/bin/env bash
set -euo pipefail

# Helper to run tests, coverage, lint and type checks quickly from the repo root.
# Usage: ./scripts/run_checks.sh

VENV=.venv
PY=${VENV}/bin/python
PIP=${VENV}/bin/pip

if [ ! -d "${VENV}" ]; then
  echo "Virtualenv not found at ${VENV}. Creating..."
  python3 -m venv ${VENV}
  ${PIP} install --upgrade pip setuptools wheel
fi

echo "Installing runtime requirements..."
${PIP} install -r requirements.txt
if [ -f gui/requirements-gui.txt ]; then
  ${PIP} install -r gui/requirements-gui.txt
fi

echo "Installing dev tools (pytest-cov, flake8, mypy)..."
${PIP} install pytest-cov flake8 mypy

echo "Running pytest with coverage..."
${PY} -m pytest --cov=excel_utils --cov-report=term-missing -q

echo "Running flake8..."
${VENV}/bin/flake8 .

echo "Running mypy..."
${VENV}/bin/mypy --ignore-missing-imports .

echo "All checks passed."
