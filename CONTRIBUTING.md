# Contributing

Thanks for contributing to Back-Doanh-Thu. This document explains how to run
the project, add code, run tests, and practical tips for working with large
Excel files (performance guidance).

Table of contents
- Development setup
- Tests
- GUI
- Packaging (Windows executable)
- Performance tips for large Excel files
- Style and tests

Development setup

1. Create a virtual environment and install the project dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Install optional GUI dependencies when working on the UI:

```bash
pip install -r gui/requirements-gui.txt
```

Running tests

Run the test suite with pytest:

```bash
python -m pytest -q
```

Note: several tests use `pytest.importorskip("pandas")` so they will be skipped
if `pandas` is not installed in your environment.

GUI

- Launch the GUI (after installing `gui/requirements-gui.txt`):

```bash
python -m gui.app
```

- The GUI is intentionally thin: business logic lives in `excel_utils` so it is
  easy to test without GUI automation.

Packaging (Windows executable)

- We use PyInstaller for producing a single-file executable. There's a CI
  workflow under `.github/workflows/build_windows_gui.yml` and a local helper
  `scripts/build_windows_gui.sh`. Building executables typically needs a
  Windows runner or to be run on Windows (or using WSL).

Performance tips for large Excel files

Working with very large Excel files can be memory- and time-intensive. Here
are pragmatic tips and patterns to keep in mind:

- Prefer CSV when possible: CSV streaming (`pandas.read_csv` with `chunksize`)
  is far more memory-efficient than `read_excel`.
- Use `usecols` and `dtype` with `pandas.read_excel` to only load required
  columns and to avoid expensive dtype inference.
- For previews or column discovery, use the `stream_preview` helper in
  `excel_utils.io` — it uses `openpyxl` in read-only mode to read only a few
  rows without loading the full workbook into memory.
- If you must process large Excel files, consider converting them first to
  CSV (if acceptable) and then process with `pandas.read_csv(..., chunksize=...)`.
- Avoid loading multiple large sheets simultaneously; process sheets one-by-one.

Style and tests

- Follow the existing project style. Add tests for new behavior. Use pytest
  and keep tests small and deterministic (create fixtures at runtime or under
  `tests/fixtures/` when necessary — do not commit PII or production data).

If you need help with a specific performance bottleneck, open an issue and
include a small sample file (redacted) and a short description of the observed
memory/time characteristics.
