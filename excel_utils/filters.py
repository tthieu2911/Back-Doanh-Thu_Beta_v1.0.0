"""Filter utilities for the Back-Doanh-Thu project.

Provides `apply_filters(df, filters, logic='AND')` where `filters` is a list
of simple filter specs like {"col": "A", "op": ">=", "value": 100}.

Supported ops: ==, !=, >, >=, <, <=, contains, in, startswith, endswith, isnull, notnull

The function keeps all business logic out of any UI so it can be unit tested.
"""
from typing import List, Dict, Any


def _validate_filters(filters: List[Dict[str, Any]]):
    if not isinstance(filters, list):
        raise TypeError("filters must be a list of filter specs")
    for f in filters:
        if not isinstance(f, dict):
            raise TypeError("each filter must be a dict")
        if "col" not in f or "op" not in f:
            raise ValueError("filter dict must contain 'col' and 'op' keys")


def apply_filters(df, filters: List[Dict[str, Any]], logic: str = "AND"):
    """Apply filters to a pandas DataFrame and return the filtered DataFrame.

    Parameters
    - df: pandas.DataFrame
    - filters: list of filter specs. Example: [{"col": "A", "op": ">=", "value": 10}]
    - logic: 'AND' (default) or 'OR' to combine multiple filters

    Returns a pandas.DataFrame with rows that match the combined filters.
    """
    _validate_filters(filters)

    if logic not in ("AND", "OR"):
        raise ValueError("logic must be 'AND' or 'OR'")

    masks = []
    for f in filters:
        col = f["col"]
        op = f["op"]
        val = f.get("value")

        series = df[col]

        if op == "==":
            masks.append(series == val)
        elif op == "!=":
            masks.append(series != val)
        elif op == ">":
            masks.append(series > val)
        elif op == ">=":
            masks.append(series >= val)
        elif op == "<":
            masks.append(series < val)
        elif op == "<=":
            masks.append(series <= val)
        elif op == "contains":
            # coerce to str then check contains; NaNs become False
            masks.append(series.astype(str).str.contains(str(val), na=False))
        elif op == "startswith":
            masks.append(series.astype(str).str.startswith(str(val), na=False))
        elif op == "endswith":
            masks.append(series.astype(str).str.endswith(str(val), na=False))
        elif op == "in":
            if not isinstance(val, (list, tuple, set)):
                raise ValueError("'in' operator requires a list/tuple/set as value")
            masks.append(series.isin(val))
        elif op == "isnull":
            masks.append(series.isna())
        elif op == "notnull":
            masks.append(series.notna())
        else:
            raise ValueError(f"Unsupported operator: {op}")

    if not masks:
        return df

    if logic == "AND":
        combined = masks[0]
        for m in masks[1:]:
            combined = combined & m
    else:
        combined = masks[0]
        for m in masks[1:]:
            combined = combined | m

    return df[combined]
