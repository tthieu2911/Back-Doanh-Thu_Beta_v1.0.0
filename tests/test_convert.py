"""Tests for select_and_rename (Convert step).
"""


def test_select_and_rename_list_mapping(tmp_path):
    pytest = __import__("pytest")
    pd = pytest.importorskip("pandas")

    from excel_utils.convert import select_and_rename

    df = pd.DataFrame({"a": [1, 2], "b": [3, 4], "c": [5, 6]})

    mapping = [("b", "B_out"), ("a", "A_out")]
    out = select_and_rename(df, mapping)

    assert list(out.columns) == ["B_out", "A_out"]
    assert out.shape == (2, 2)


def test_select_and_rename_dict_mapping_and_duplicates(tmp_path):
    pytest = __import__("pytest")
    pd = pytest.importorskip("pandas")

    from excel_utils.convert import select_and_rename

    df = pd.DataFrame({"a": [1, 2], "b": [3, 4], "c": [5, 6]})

    mapping = {"a": "X", "b": "X"}  # duplicate dst name allowed
    out = select_and_rename(df, mapping)

    assert list(out.columns) == ["X", "X"]
    assert out.shape == (2, 2)


def test_select_and_rename_missing_src_raises():
    pytest = __import__("pytest")
    pd = pytest.importorskip("pandas")

    from excel_utils.convert import select_and_rename

    df = pd.DataFrame({"a": [1, 2]})

    try:
        select_and_rename(df, [("missing", "out")])
        assert False, "expected KeyError for missing source column"
    except KeyError:
        pass
