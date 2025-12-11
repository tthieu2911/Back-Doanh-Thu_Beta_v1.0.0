def test_write_excel_bad_type_and_stream_preview_edge(tmp_path):
    pytest = __import__("pytest")
    pd = pytest.importorskip("pandas")

    from excel_utils.io import write_excel, stream_preview

    # write_excel should raise on unsupported type
    try:
        write_excel(123, str(tmp_path / "out.xlsx"))
        assert False, "Expected TypeError"
    except TypeError:
        pass

    # create a real file and request a missing sheet
    df = pd.DataFrame({"a": [1]})
    f = tmp_path / "one.xlsx"
    df.to_excel(str(f), index=False)

    try:
        stream_preview(str(f), sheet_name="NoSuchSheet")
        assert False, "Expected ValueError for missing sheet"
    except ValueError:
        pass

    # create an empty workbook using openpyxl to trigger StopIteration path
    try:
        import openpyxl
    except Exception:
        pytest.skip("openpyxl required for this test")

    wb = openpyxl.Workbook()
    # remove default sheet rows by creating a new empty sheet
    p = tmp_path / "empty.xlsx"
    wb.save(str(p))
    headers, rows = stream_preview(str(p), nrows=5)
    assert headers == [] and rows == []


def test_preview_excel_reads_nrows(tmp_path):
    pytest = __import__("pytest")
    pd = pytest.importorskip("pandas")

    from excel_utils.io import preview_excel, write_excel

    df = pd.DataFrame({"a": list(range(5))})
    f = tmp_path / "p.xlsx"
    write_excel(df, str(f))

    pr = preview_excel(str(f), nrows=2)
    if isinstance(pr, dict):
        pr = pr[next(iter(pr.keys()))]
    assert pr.shape[0] == 2

def test_import_file_multisheet(tmp_path):
    pytest = __import__("pytest")
    pd = pytest.importorskip("pandas")

    from excel_utils.io import import_file, write_excel

    a = pd.DataFrame({"x": [1]})
    b = pd.DataFrame({"x": [2]})
    src = tmp_path / "multi2.xlsx"
    write_excel({"First": a, "Second": b}, str(src))

    cols, preview = import_file(str(src))
    assert "x" in cols


def test_read_excel_efficient_with_dtype_and_engine(tmp_path):
    pytest = __import__("pytest")
    pd = pytest.importorskip("pandas")

    from excel_utils.io import read_excel_efficient, write_excel

    df = pd.DataFrame({"a": [1, 2, 3], "b": ["x", "y", "z"]})
    f = tmp_path / "d.xlsx"
    write_excel(df, str(f))

    out = read_excel_efficient(str(f), dtype={"a": str}, engine="openpyxl")
    if isinstance(out, dict):
        out = out[next(iter(out.keys()))]
    # dtype applied: a should be object/string
    assert out["a"].dtype == object


def test_stream_preview_with_sheetname(tmp_path):
    pytest = __import__("pytest")
    pd = pytest.importorskip("pandas")

    from excel_utils.io import stream_preview, write_excel

    df = pd.DataFrame({"c": [1, 2, 3]})
    f = tmp_path / "ss.xlsx"
    write_excel(df, str(f))

    headers, rows = stream_preview(str(f), nrows=2, sheet_name="Sheet1")
    assert headers and len(rows) == 2

def test_import_file_single_sheet_explicit(tmp_path):
    pytest = __import__("pytest")
    pd = pytest.importorskip("pandas")

    from excel_utils.io import import_file, write_excel

    df = pd.DataFrame({"a": [1]})
    f = tmp_path / "one2.xlsx"
    write_excel(df, str(f))

    cols, preview = import_file(str(f), sheet_name="Sheet1")
    assert "a" in cols


def test_stream_preview_stopiteration_in_rows(tmp_path):
    pytest = __import__("pytest")
    pd = pytest.importorskip("pandas")

    from excel_utils.io import stream_preview, write_excel

    df = pd.DataFrame({"c": [1]})
    f = tmp_path / "few.xlsx"
    write_excel(df, str(f))

    headers, rows = stream_preview(str(f), nrows=5)
    # header present, but only 1 data row so loop will hit StopIteration and break
    assert headers and len(rows) == 1
