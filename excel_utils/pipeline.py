"""High-level pipeline helpers to run Import -> Calculate -> Convert -> Export.

This module provides lightweight orchestration functions that keep business
logic in testable units while wiring the end-to-end flow used by CLI/GUI.
"""
from typing import List, Dict, Any, Optional, Iterable, Tuple


def list_columns(path: str, sheet_name: Optional[str] = None) -> List[str]:
    """Return normalized column names for the given Excel file and sheet.

    Uses `import_file` under the hood and returns only the columns list.
    """
    from .io import import_file

    cols, _ = import_file(path, sheet_name=sheet_name, nrows_preview=1)
    return cols


def process_file(
    src_path: str,
    dst_path: str,
    filters: Optional[List[Dict[str, Any]]] = None,
    mapping: Optional[Iterable[Tuple[str, str]]] = None,
    sheet_name: Optional[str] = None,
) -> Dict[str, object]:
    """Process a single Excel file end-to-end.

    Steps:
    - Read full sheet into DataFrame
    - Apply filters (if provided)
    - Select and rename columns (if mapping provided)
    - Export to dst_path

    Returns a small summary dict: {"rows_in": int, "rows_out": int, "columns_out": List[str]}
    """
    pd = __import__("pandas")

    from .io import _ensure_pandas

    # ensure pandas available
    pd = _ensure_pandas()

    # read full dataframe
    df = pd.read_excel(src_path, sheet_name=sheet_name)
    # pandas.read_excel may return a dict when sheet_name=None; pick the first sheet
    if isinstance(df, dict):
        df = next(iter(df.values()))
    rows_in = df.shape[0]

    # apply filters
    if filters:
        from .filters import apply_filters

        df = apply_filters(df, filters, logic="AND")

    # apply mapping
    if mapping:
        from .convert import select_and_rename

        df = select_and_rename(df, mapping)

    # export
    from .convert import export_to_excel

    export_to_excel(df, dst_path)

    return {"rows_in": rows_in, "rows_out": df.shape[0], "columns_out": list(df.columns)}


def process_files(files: List[str], dst_dir: str, **kwargs):
    """Process multiple files sequentially and return a list of summaries.

    Each source file will be processed one-by-one. `dst_dir` is the directory
    where the output files will be written with the same basename as the source.
    """
    import os
    results = []
    for f in files:
        base = os.path.basename(f)
        dst = os.path.join(dst_dir, base)
        results.append(process_file(f, dst, **kwargs))
    return results
