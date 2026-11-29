import pytest

from app.routes.auth import _normalize_email


def test_normalize_email_trims_and_lowercases():
    assert _normalize_email("  PERSON@Example.COM ") == "person@example.com"


@pytest.mark.parametrize("value", [None, 123, "", "   ", [], {}])
def test_normalize_email_rejects_missing_or_non_string_values(value):
    with pytest.raises(ValueError, match="email must be a non-empty string"):
        _normalize_email(value)
