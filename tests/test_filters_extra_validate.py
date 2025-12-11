def test_validate_filters_errors():
    from excel_utils.filters import _validate_filters

    try:
        _validate_filters({})
        assert False, "expected TypeError for non-list"
    except TypeError:
        pass

    try:
        _validate_filters([1, 2, 3])
        assert False, "expected TypeError for non-dict elements"
    except TypeError:
        pass

    try:
        _validate_filters([{"col": "a"}])
        assert False, "expected ValueError for missing op"
    except ValueError:
        pass
