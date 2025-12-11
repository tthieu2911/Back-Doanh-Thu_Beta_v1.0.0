 # Prompts — canonical templates and task-specific prompts

Use these templates when interacting with automation or contributors. They include project-level requests plus task-specific prompts for implementing the user story in `.github/legacies.md`.

## 1) Project summary

Prompt:
"""
Provide a concise summary (3-6 sentences) of the Python project located at `/<repo-root>` focusing on: purpose, main modules, dependencies, and recommended next steps for a new contributor.
"""

## 2) Implement the Import task (code + tests)

Prompt:
"""
Implement an `import_file(path: str)` function in `excel_utils` that:
- returns a tuple (columns: List[str], preview: pandas.DataFrame) for the first sheet
- handles missing values and normalizes header whitespace
- raises informative errors when the file is missing or corrupted

Requirements:
- Add unit tests (pytest) verifying header detection and preview behavior using synthetic fixtures in `tests/fixtures/`.
- Keep third-party dependencies minimal (pandas + openpyxl allowed).

Return: apply code edits and tests, then run pytest.
"""

## 3) Implement the Calculate (filter) task

Prompt:
"""
Add a function `apply_filters(df, filters)` where `filters` is a serializable list of simple filter objects, e.g. `[{"col": "A", "op": ">=", "value": 100}]`.

Requirements:
- Implement combinators (AND/OR) and a small validator for filter specs.
- Add unit tests for numeric, string, and missing-value filtering.
"""

## 4) Implement Convert + Export

Prompt:
"""
Add a function `select_and_rename(df, mapping)` where `mapping` is an ordered list of tuples `(src_col, dst_col)` or dict mapping. Provide `export_to_excel(df, path)` that writes the result.

Requirements:
- Tests for renaming, duplicate names, and preserving order.
"""

## 5) Generate test fixtures prompt

Prompt:
"""
Create a small synthetic Excel workbook (3 sheets) with representative edge cases (empty cells, mixed types, duplicated headers, trailing whitespace). Save it under `tests/fixtures/sample.xlsx` and include a short test that uses it.
"""

## 6) Packaging + Windows executable prompt

Prompt:
"""
Provide a PyInstaller spec and a short `scripts/build_windows.sh` (or CI job) that produces a Windows executable for the CLI. Include a README section explaining how to build and test the exe on Windows.
"""

## 7) PR / commit message helper

Template:
"""
Title: feat: implement [Import|Calculate|Convert|Export] — <short>

Summary:
- What changed.

Testing:
- How to run tests locally.

Notes:
- Any known limitations.
"""


## 8) Desktop GUI / Windows application prompt

Prompt:
"""
Design and implement a lightweight desktop GUI for the project that allows users to perform the Import, Calculate, Convert and Export tasks interactively.

Requirements:
- Use a cross-platform GUI toolkit that packages well to Windows executables (recommendations: PySimpleGUI (Tkinter), PySide/PyQt, or DearPyGui). If using PySide/PyQt, justify licensing and size impact.
- Provide a minimal GUI with these screens/flows:
	1. File selector and column discovery (Import)
	2. Filter builder UI to compose simple filters (Calculate)
	3. Column selection / rename UI (Convert)
	4. Export step with preview and Save dialog (Export)
- Keep business logic in `excel_utils` (non-GUI) so it is testable.
- Add at least one high-level integration test that exercises the GUI main flow headlessly where possible (or provide instructions for manual verification).

Deliverables:
- `gui/` or `src/gui/` with the GUI entrypoint and a README with run/package instructions.
- If packaging to a Windows exe is desired, provide a PyInstaller spec and a CI job (or script) to build and upload the artifact.
"""

