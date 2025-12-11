"""Conversion helpers: select and rename columns, and export results.

Functions here are UI-agnostic and operate on pandas.DataFrame objects. The
primary function `select_and_rename` accepts either an ordered list of
tuples `(src_col, dst_col)` or a mapping (dict) preserving insertion order.
"""
from typing import Iterable, Tuple, Union, Dict


def select_and_rename(df, mapping: Union[Iterable[Tuple[str, str]], Dict[str, str]]):
    """Return a new DataFrame selecting columns from `df` in the order
    specified by `mapping` and renaming them to the destination names.

    Parameters
    - df: pandas.DataFrame
    - mapping: either an ordered iterable of (src_col, dst_col) tuples, or a
      dict-like mapping {src_col: dst_col}. When a dst_col equals another
      dst_col (duplicate), duplicates are allowed in the output (columns will
      be duplicated accordingly).

    Behavior / errors
    - If a src_col is not present in `df`, raises KeyError.
    - Preserves the order of `mapping`.

    Returns a new pandas.DataFrame.
    """
    # Accept dict or iterable of tuples
    if isinstance(mapping, dict):
        items = list(mapping.items())
    else:
        items = list(mapping)

    # Build result columns
    cols = []
    dst_names = []
    for src, dst in items:
        if src not in df.columns:
            raise KeyError(f"Source column not found in DataFrame: {src}")
        cols.append(src)
        dst_names.append(dst)

    # Create the result DataFrame with selected columns in order
    result = df.loc[:, cols].copy()

    # If dst names are same length as cols, assign
    result.columns = dst_names

    return result


def export_to_excel(df, path: str, engine: str = "openpyxl"):
    """Simple wrapper to write DataFrame to Excel using existing I/O helpers.

    This function keeps the convert module focused on conversion and delegates
    actual writing to `excel_utils.io.write_excel` to avoid duplication.
    """
    # import locally to avoid circular imports at module load time
    from .io import write_excel

    write_excel(df, path, engine=engine)
