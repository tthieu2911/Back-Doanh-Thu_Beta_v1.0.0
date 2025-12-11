"""Tests for excel_utils.apply_filters

These tests cover numeric, string and missing-value filters as well as OR logic.
"""


def test_numeric_filter_and(tmp_path):
    pytest = __import__("pytest")
    pd = pytest.importorskip("pandas")

    from excel_utils.filters import apply_filters

    df = pd.DataFrame({"a": [1, 2, 3, 4], "b": [10, 20, 30, 40]})

    out = apply_filters(df, [{"col": "a", "op": ">=", "value": 2}, {"col": "b", "op": "<", "value": 40}], logic="AND")
    assert list(out["a"]) == [2, 3]


def test_string_contains_and(tmp_path):
    pytest = __import__("pytest")
    pd = pytest.importorskip("pandas")

    from excel_utils.filters import apply_filters

    df = pd.DataFrame({"name": ["Alice", "Bob", "Charlie", None]})
    out = apply_filters(df, [{"col": "name", "op": "contains", "value": "li"}], logic="AND")
    assert list(out["name"]) == ["Alice", "Charlie"]


def test_missing_and_or(tmp_path):
    pytest = __import__("pytest")
    pd = pytest.importorskip("pandas")

    from excel_utils.filters import apply_filters

    df = pd.DataFrame({"x": [None, 1, 2, None], "y": ["a", "b", "a", "c"]})

    # isnull
    out1 = apply_filters(df, [{"col": "x", "op": "isnull"}], logic="AND")
    assert len(out1) == 2

    # OR logic
    out2 = apply_filters(df, [{"col": "x", "op": "isnull"}, {"col": "y", "op": "==", "value": "b"}], logic="OR")
    # rows: index 0 (x is null), index 1 (y == 'b'), index 3 (x is null)
    assert len(out2) == 3
