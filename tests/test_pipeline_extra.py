def test_process_file_with_multisheet(tmp_path):
    pytest = __import__("pytest")
    pd = pytest.importorskip("pandas")

    from excel_utils.pipeline import process_file
    from excel_utils.io import write_excel

    a = pd.DataFrame({"id": [1, 2], "v": [10, 20]})
    b = pd.DataFrame({"id": [3], "v": [30]})
    src = tmp_path / "multi.xlsx"
    write_excel({"Sheet1": a, "Other": b}, str(src))

    dst = tmp_path / "out.xlsx"
    summary = process_file(str(src), str(dst))
    assert summary["rows_in"] == 2
    assert summary["rows_out"] == 2


def test_process_files_batch(tmp_path):
    pytest = __import__("pytest")
    pd = pytest.importorskip("pandas")

    from excel_utils.pipeline import process_files
    from excel_utils.io import write_excel

    a = pd.DataFrame({"id": [1], "v": [10]})
    s1 = tmp_path / "a.xlsx"
    s2 = tmp_path / "b.xlsx"
    write_excel(a, str(s1))
    write_excel(a, str(s2))

    res = process_files([str(s1), str(s2)], str(tmp_path))
    assert isinstance(res, list) and len(res) == 2
