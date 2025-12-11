# excel_utils — small Excel helper utilities

This small scaffold provides helpers for working with Excel files in Python.

Files created:

- `excel_utils/` — package with `io.py` and `utils.py`.
- `scripts/convert_excel.py` — small demo CLI.
- `tests/test_basic.py` — tests (one pure-Python, one pandas-backed skipped if pandas missing).
- `requirements.txt` — dependencies for working with Excel files.

Quick start

1. Create a virtual environment and install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Run tests:

```bash
python -m pytest -q
```

3. Example usage from Python:

```python
from excel_utils import read_excel, preview_excel

df = preview_excel("some_file.xlsx", nrows=10)
```

Notes

- The I/O helpers use pandas under the hood. If pandas isn't installed, the
  functions raise a clear ImportError explaining how to install dependencies.
