def test_read_excel_efficient_and_stream_preview(tmp_path):
    pytest = __import__("pytest")
    pd = pytest.importorskip("pandas")

    from excel_utils.io import read_excel_efficient, stream_preview, write_excel

    df = pd.DataFrame({"a": list(range(10)), "b": [f"s{i}" for i in range(10)]})
    f = tmp_path / "data.xlsx"
    write_excel(df, str(f))

    # usecols and nrows
    small = read_excel_efficient(str(f), usecols=["a"], nrows=3)
    # pandas.read_excel may return a dict when sheet_name is None; pick first sheet
    if isinstance(small, dict):
        small = small[next(iter(small.keys()))]
    assert list(small.columns) == ["a"]
    assert small.shape[0] == 3

    # stream preview should return header and rows
    headers, rows = stream_preview(str(f), nrows=2)
    # headers may be strings like 'a' and 'b'
    assert headers[0].strip().lower() == "a"
    assert len(rows) == 2


def test_write_excel_with_dict(tmp_path):
    pytest = __import__("pytest")
    pd = pytest.importorskip("pandas")

    from excel_utils.io import write_excel, read_excel

    a = pd.DataFrame({"x": [1, 2]})
    b = pd.DataFrame({"y": [3, 4]})
    out = tmp_path / "multi.xlsx"
    write_excel({"A": a, "B": b}, str(out))

    # read back all sheets
    got = read_excel(str(out), sheet_name=None)
    assert isinstance(got, dict)
    assert "A" in got and "B" in got


def test_import_file_bad_file_raises(tmp_path):
    from excel_utils.io import import_file

    # create an invalid file with .xlsx extension
    f = tmp_path / "bad.xlsx"
    f.write_text("not an excel file")

    try:
        import_file(str(f))
        assert False, "Expected ValueError"
    except ValueError:
        pass
