VENV?=.venv
PY=$(VENV)/bin/python
PIP=$(VENV)/bin/pip
FLAKE8=$(VENV)/bin/flake8
MYPY=$(VENV)/bin/mypy

.PHONY: help venv install install-dev test coverage lint typecheck check run-gui clean

help:
	@echo "Makefile targets:"
	@echo "  make venv           Create virtualenv at .venv"
	@echo "  make install        Install runtime dependencies (requirements.txt)"
	@echo "  make install-dev    Install dev dependencies (flake8, mypy, pytest-cov)"
	@echo "  make test           Run pytest"
	@echo "  make coverage       Run pytest with coverage report"
	@echo "  make lint           Run flake8"
	@echo "  make typecheck      Run mypy (ignore-missing-imports by default)"
	@echo "  make check          Run coverage + lint + typecheck"
	@echo "  make run-gui        Launch the GUI (requires display)"
	@echo "  make clean          Remove temporary build/test artifacts"

venv:
	python3 -m venv $(VENV)
	$(PIP) install --upgrade pip setuptools wheel

install: venv
	$(PIP) install -r requirements.txt
	@if [ -f gui/requirements-gui.txt ]; then $(PIP) install -r gui/requirements-gui.txt; fi

install-dev: install
	$(PIP) install pytest-cov flake8 mypy

test:
	$(PY) -m pytest

coverage:
	$(PY) -m pytest --cov=excel_utils --cov-report=term-missing -v

lint:
	$(FLAKE8) .

typecheck:
	$(MYPY) --ignore-missing-imports .

check: coverage lint typecheck

run-gui:
	@echo "Launching GUI (requires a display). Activate your venv first if you prefer."
	$(PY) gui/app.py

clean:
	rm -rf build dist *.spec .pytest_cache .coverage
