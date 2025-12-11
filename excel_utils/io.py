"""Excel I/O helpers that lazily import pandas.

These functions try to import pandas on demand and raise a clear ImportError
if pandas is not available. This keeps the package import cheap for users
who only need pure-Python utilities.
"""
from typing import Optional, List, Tuple
from pathlib import Path
import re


def _ensure_pandas():
    try:
        import pandas as pd
    except Exception as e:  # pragma: no cover - import behavior
        raise ImportError(
            "pandas is required for Excel I/O. Install it with `pip install pandas openpyxl`"
        ) from e
    return pd


def read_excel(path: str, sheet_name: Optional[str] = None):
    """Read an Excel file and return a pandas.DataFrame or dict of DataFrames.

    Parameters
    - path: path-like to an .xlsx/.xls file
    - sheet_name: sheet name or None for default behavior
    """
    pd = _ensure_pandas()
    return pd.read_excel(path, sheet_name=sheet_name)


def write_excel(df, path: str, engine: str = "openpyxl", sheet_name: str = "Sheet1"):
    """Write a DataFrame to an Excel file.

    This function expects a pandas.DataFrame or a dict of DataFrames.
    """
    pd = _ensure_pandas()
    # If the user passed a DataFrame-like object, use to_excel; if dict, use ExcelWriter
    if hasattr(df, "to_excel"):
        df.to_excel(path, index=False, engine=engine, sheet_name=sheet_name)
    elif isinstance(df, dict):
        with pd.ExcelWriter(path, engine=engine) as writer:
            for name, d in df.items():
                d.to_excel(writer, sheet_name=name, index=False)
    else:
        raise TypeError("df must be a pandas.DataFrame or dict of DataFrames")


def preview_excel(path: str, nrows: int = 5, sheet_name: Optional[str] = None):
    """Return the first `nrows` rows of the first sheet (or named sheet).

    Returns a pandas.DataFrame.
    """
    pd = _ensure_pandas()
    return pd.read_excel(path, sheet_name=sheet_name, nrows=nrows)


def import_file(path: str, sheet_name: Optional[str] = None, nrows_preview: int = 5) -> Tuple[List[str], object]:
    """Import the first sheet (or `sheet_name`) from an Excel file.

    Returns a tuple (columns: List[str], preview: pandas.DataFrame).

    Behavior:
    - Ensures file exists and raises FileNotFoundError when missing.
    - Raises ValueError when pandas cannot parse the file (corrupted / unsupported).
    - Normalizes header names: trims whitespace, collapses internal whitespace,
      replaces empty/missing names with "Column_{i}".
    - Returns a preview DataFrame with normalized headers.
    """
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"Excel file not found: {path}")

    pd = _ensure_pandas()

    try:
        raw = pd.read_excel(path, sheet_name=sheet_name, nrows=nrows_preview)
    except Exception as e:
        raise ValueError(f"Failed to read Excel file {path}: {e}") from e

    # If pandas returned a dict (multiple sheets), pick the first sheet
    if isinstance(raw, dict):
        first_key = next(iter(raw.keys()))
        df = raw[first_key]
    else:
        df = raw

    # Normalize column names
    new_cols: List[str] = []
    for i, col in enumerate(df.columns):
        # Treat None/NaN/empty and pandas-generated unnamed columns as missing
        col_str = "" if col is None else str(col)
        is_missing = (
            col is None
            or (hasattr(pd, "isna") and pd.isna(col))
            or col_str.strip() == ""
            or re.match(r"^Unnamed:\s*\d+$", col_str)
        )
        if is_missing:
            new_name = f"Column_{i}"
        else:
            s = col_str.strip()
            s = re.sub(r"\s+", " ", s)
            new_name = s
        new_cols.append(new_name)

    # Build preview with normalized columns
    preview = df.head(nrows_preview).copy()
    preview.columns = new_cols

    return new_cols, preview


def read_excel_efficient(
    path: str,
    sheet_name: Optional[str] = None,
    usecols=None,
    dtype=None,
    engine: Optional[str] = None,
    nrows: Optional[int] = None,
) :
    """A thin wrapper around pandas.read_excel that exposes common
    performance knobs (usecols, dtype, engine, nrows). This lets callers
    limit memory by selecting only needed columns and controlling dtype
    inference.

    - usecols: list-like or callable passed to pandas.read_excel
    - dtype: dict mapping column -> dtype
    - engine: optional engine name (openpyxl, xlrd)
    - nrows: limit number of rows read (preview)
    """
    pd = _ensure_pandas()
    read_kwargs = {}
    if usecols is not None:
        read_kwargs["usecols"] = usecols
    if dtype is not None:
        read_kwargs["dtype"] = dtype
    if engine is not None:
        read_kwargs["engine"] = engine
    if nrows is not None:
        read_kwargs["nrows"] = nrows

    # pandas has multiple implementations depending on engine; let pandas
    # handle the details but provide these useful knobs here.
    return pd.read_excel(path, sheet_name=sheet_name, **read_kwargs)


def stream_preview(path: str, nrows: int = 5, sheet_name: Optional[str] = None):
    """Return a lightweight preview of the first `nrows` rows using openpyxl
    read-only mode to avoid loading the full workbook into memory.

    Returns a tuple (columns, rows) where rows is a list of lists (stringified
    cell values). This is intended for quick previews and column discovery.
    """
    try:
        import openpyxl
    except Exception as e:  # pragma: no cover - optional dep
        raise ImportError("openpyxl is required for stream_preview; install it with `pip install openpyxl`") from e

    wb = openpyxl.load_workbook(filename=path, read_only=True, data_only=True)
    # choose sheet
    if sheet_name:
        if sheet_name not in wb.sheetnames:
            raise ValueError(f"Sheet {sheet_name} not found in workbook")
        ws = wb[sheet_name]
    else:
        ws = wb[wb.sheetnames[0]]

    rows = []
    iter_rows = ws.iter_rows(values_only=True)
    try:
        header = next(iter_rows)
    except StopIteration:
        return [], []

    # normalize header to strings
    headers = [str(h).strip() if h is not None else "" for h in header]

    for _ in range(nrows):
        try:
            r = next(iter_rows)
        except StopIteration:
            break
        rows.append([("" if c is None else c) for c in r])

    wb.close()
    return headers, rows
