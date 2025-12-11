"""Tests for excel_utils.import_file

These tests create a small Excel file at runtime and verify that
`import_file` returns normalized headers and a preview DataFrame.
"""


def test_import_file_basic(tmp_path):
    pytest = __import__("pytest")
    pd = pytest.importorskip("pandas")

    from excel_utils.io import import_file

    # Create a small DataFrame with messy headers and write to Excel
    df = pd.DataFrame(
        {
            " A  ": [1, 2, 3],
            None: ["x", "y", "z"],
            "B   C": [10, 20, 30],
        }
    )

    f = tmp_path / "sample.xlsx"
    df.to_excel(str(f), index=False)

    cols, preview = import_file(str(f), nrows_preview=2)
    assert cols == ["A", "Column_1", "B C"]
    assert list(preview.columns) == cols
    assert preview.shape[0] == 2


def test_import_file_missing_raises():
    from excel_utils.io import import_file

    missing = "this_file_does_not_exist.xlsx"
    try:
        import_file(missing)
        assert False, "expected FileNotFoundError"
    except FileNotFoundError:
        pass
