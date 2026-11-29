import pytest

from app.routes.leaves import _normalize_reviewer_note


def test_reviewer_note_trims_whitespace():
    assert _normalize_reviewer_note("  Approved after review  ") == "Approved after review"


def test_reviewer_note_allows_missing_or_blank_value():
    assert _normalize_reviewer_note(None) is None
    assert _normalize_reviewer_note("") is None
    assert _normalize_reviewer_note("   ") is None


@pytest.mark.parametrize("value", [123, [], {}])
def test_reviewer_note_rejects_non_string_values(value):
    with pytest.raises(ValueError, match="note must be a string"):
        _normalize_reviewer_note(value)
