import pytest

from app.routes.attendance import _normalize_manual_reason


def test_manual_reason_trims_surrounding_whitespace():
    assert _normalize_manual_reason("  Forgot to check in  ") == "Forgot to check in"


@pytest.mark.parametrize("value", ["", "   "])
def test_manual_reason_rejects_blank_text(value):
    with pytest.raises(ValueError, match="reason cannot be empty"):
        _normalize_manual_reason(value)


@pytest.mark.parametrize("value", [None, 123, [], {}])
def test_manual_reason_rejects_non_string_values(value):
    with pytest.raises(ValueError, match="reason must be a string"):
        _normalize_manual_reason(value)
