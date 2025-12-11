"""Basic tests for the excel_utils package.

One test is pure-Python (no external deps). Another uses pandas but will be
skipped if pandas isn't installed in the environment.
"""
from excel_utils.utils import normalize_sheet_name


def test_normalize_sheet_name_basic():
    assert normalize_sheet_name(" Hello World ") == "Hello_World"
    assert normalize_sheet_name("") == "Sheet1"
    assert normalize_sheet_name(None) == "Sheet1"
    long_name = "a" * 100
    assert len(normalize_sheet_name(long_name)) == 31


def test_read_write_roundtrip(tmp_path):
    pytest = __import__("pytest")
    pd = pytest.importorskip("pandas")

    from excel_utils import write_excel, read_excel

    df = pd.DataFrame({"a": [1, 2, 3], "b": ["x", "y", "z"]})

    f = tmp_path / "roundtrip.xlsx"
    write_excel(df, str(f))
    out = read_excel(str(f))
    # read_excel may return DataFrame or dict, handle both
    if isinstance(out, dict):
        out_df = out[list(out.keys())[0]]
    else:
        out_df = out
    assert list(out_df.columns) == ["a", "b"]
    assert out_df.shape[0] == 3
