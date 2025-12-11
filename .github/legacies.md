# BACK DOANH THU

## OVERALL

- This is a Python 3+ project
- Packed as an executable package to be run in Windows 11 OS
# BACK DOANH THU

## OVERALL

- This is a Python 3+ project
- Packed as an executable package to be run in Windows 11 OS
- THIS SHOULD BE OPENED AS A WINDOWS DESKTOP APPLICATION
- Task:
  - Import
    + Select Excel legacy file(s)
    + Populate selected Excel file's columns list
    + File must be selected and loaded one-by-one
    + More than 1 file can be selected
  - Calculate
    + Column(s) of select file(s) can be selected to filter
    + Add filter conditions to the selected columns
    + Filter to have the set of satified records
    + Column(s) of 1 file can selected at once (not columns of multiple files)
  - Convert
    + Column(s) of select file(s) can be selected to export
    + Selected column(s) can be the same name(s)
    + Selected column(s) can be the different name(s)
    + Column(s) of 1 file can selected at once (not columns of multiple files)
  - Export
    + Selected original column(s)' value of the filtered records will be collected
    + Ready to export a new Excel files with defined column(s) names from [Convert] task

## Scope & Goals

This repository will provide a small, testable Python package and a lightweight CLI/GUI wrapper (or packaged executable) that implements the above tasks. The minimum viable product (MVP) goals are:

- Provide programmatic Excel import with column discovery and preview.
- Implement a declarative filter builder (simple expressions and selection UI/CLI flags).
- Allow selecting and renaming columns for export, and produce an output Excel workbook.
- Include automated tests and CI to validate behavior on push/PR.
- Provide packaging instructions and a reproducible build to produce a Windows executable (e.g., PyInstaller or similar).

## Deliverables and acceptance criteria

- Code: `excel_utils` package exposing the import/preview/filter/convert/export functions with clear docs and tests.
- CLI: `scripts/convert_excel.py` or an expanded CLI to run an end-to-end flow.
- Tests: unit tests for pure-Python logic and integration tests that exercise the Excel I/O (these may use synthetic sample files stored in `tests/fixtures/`).
- CI: GitHub Actions workflow that installs deps and runs tests on push/PR.
- Packaging: documented steps (and optionally a build script) to create a Windows executable.

Acceptance criteria (example):

- Import: given a valid Excel file, `import_file(path)` returns a list of columns and a preview (first N rows).
- Calculate: given a DataFrame and a filter specification, `apply_filters(df, filters)` returns the correctly filtered rows.
- Convert: given a source DataFrame and a mapping of selected->output column names, exported file contains only the selected columns with the requested names.
- Export: the produced output file opens in Excel and contains the right headers and row counts.

## Test data and fixtures

- Use synthetic CSV or `.xlsx` fixtures under `tests/fixtures/` to avoid committing any production or personal data.
- Keep fixtures small (tens of rows) and representative of typical legacy files (mixed types, empty cells, duplicated headers).

## Packaging & Windows build notes

- Prefer `pyproject.toml` and modern tooling for library code, but packaging to a Windows executable can be done with `PyInstaller` or `cx_Freeze`.
- The CI should not publish builds automatically until signing and QA are in place.

## Migration notes

- If migrating from older spreadsheets (`.xls`) to modern `.xlsx`, prefer `openpyxl` for `.xlsx` and use `xlrd`/`pyxlsb` solely when required. Note: `xlrd` newer versions removed `.xlsx` support — specify engine explicitly when needed.

## Legacy scripts and history

- Original project name: `Back-Doanh-Thu` — early internal beta used Excel-centric reports.

If you have older scripts or archives, list their paths and owners here so they can be reviewed and migrated into the new codebase.
