def test_list_columns_reads_headers(tmp_path):
    pytest = __import__("pytest")
    pd = pytest.importorskip("pandas")

    from excel_utils.pipeline import list_columns
    from excel_utils.io import write_excel

    df = pd.DataFrame({"one": [1]})
    f = tmp_path / "c.xlsx"
    write_excel(df, str(f))

    cols = list_columns(str(f))
    assert "one" in cols
