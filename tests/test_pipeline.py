"""End-to-end pipeline tests (Import -> Filter -> Convert -> Export).

Creates an input Excel file at runtime, runs `process_file`, and validates output.
"""


def test_end_to_end_pipeline(tmp_path):
    pytest = __import__("pytest")
    pd = pytest.importorskip("pandas")

    from excel_utils.pipeline import process_file

    # create input file
    df = pd.DataFrame({"id": [1, 2, 3, 4], "val": [10, 20, 30, 40], "name": ["a", "b", "c", "d"]})
    src = tmp_path / "in.xlsx"
    df.to_excel(str(src), index=False)

    dst = tmp_path / "out.xlsx"

    # filter: keep val >= 20
    filters = [{"col": "val", "op": ">=", "value": 20}]
    mapping = [("id", "ID"), ("name", "Name")]

    summary = process_file(str(src), str(dst), filters=filters, mapping=mapping)

    assert summary["rows_in"] == 4
    assert summary["rows_out"] == 3
    assert summary["columns_out"] == ["ID", "Name"]

    # load output and verify
    out_df = pd.read_excel(str(dst))
    assert list(out_df.columns) == ["ID", "Name"]
    assert out_df.shape[0] == 3
