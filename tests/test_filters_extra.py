def test_filter_operators_cover_more_cases(tmp_path):
    pytest = __import__("pytest")
    pd = pytest.importorskip("pandas")

    from excel_utils.filters import apply_filters

    df = pd.DataFrame({
        "n": [1, 2, 3, 4, 5],
        "s": ["apple", "banana", "apricot", "berry", None],
    })

    # numeric comparisons
    out = apply_filters(df, [{"col": "n", "op": ">", "value": 3}])
    assert list(out["n"]) == [4, 5]

    out = apply_filters(df, [{"col": "n", "op": "<=", "value": 2}])
    assert list(out["n"]) == [1, 2]

    # startswith / endswith
    out = apply_filters(df, [{"col": "s", "op": "startswith", "value": "ap"}])
    assert list(out["s"]) == ["apple", "apricot"]

    out = apply_filters(df, [{"col": "s", "op": "endswith", "value": "na"}])
    assert list(out["s"]) == ["banana"]

    # in operator
    out = apply_filters(df, [{"col": "n", "op": "in", "value": [1, 3, 5]}])
    assert list(out["n"]) == [1, 3, 5]

    # isnull / notnull
    out = apply_filters(df, [{"col": "s", "op": "isnull"}])
    assert len(out) == 1


def test_filters_additional_ops_and_errors(tmp_path):
    pytest = __import__("pytest")
    pd = pytest.importorskip("pandas")

    from excel_utils.filters import apply_filters

    df = pd.DataFrame({"n": [1, 2, 3], "s": ["a", None, "c"]})

    # != operator
    out = apply_filters(df, [{"col": "n", "op": "!=", "value": 2}])
    assert list(out["n"]) == [1, 3]

    # < operator
    out = apply_filters(df, [{"col": "n", "op": "<", "value": 3}])
    assert list(out["n"]) == [1, 2]

    # notnull
    out = apply_filters(df, [{"col": "s", "op": "notnull"}])
    assert len(out) == 2

    # unsupported operator raises
    try:
        apply_filters(df, [{"col": "n", "op": "unknown"}])
        assert False, "expected ValueError for unsupported op"
    except ValueError:
        pass

    # 'in' operator with bad value raises
    try:
        apply_filters(df, [{"col": "n", "op": "in", "value": 123}])
        assert False, "expected ValueError for bad 'in' value"
    except ValueError:
        pass

    # empty filters should return the original df
    out = apply_filters(df, [])
    assert out.equals(df)


def test_apply_filters_bad_logic_raises(tmp_path):
    pytest = __import__("pytest")
    pd = pytest.importorskip("pandas")

    from excel_utils.filters import apply_filters

    df = pd.DataFrame({"a": [1, 2]})
    try:
        apply_filters(df, [{"col": "a", "op": ">", "value": 1}], logic="XOR")
        assert False, "expected ValueError for bad logic"
    except ValueError:
        pass
