import pytest
from datetime import date

from app.utils.validation import parse_date


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("2024-02-29", date(2024, 2, 29)),
        ("2000-01-01", date(2000, 1, 1)),
        ("2026-12-31", date(2026, 12, 31)),
    ],
)
def test_parse_date_accepts_valid_calendar_dates(value, expected):
    assert parse_date(value) == expected


@pytest.mark.parametrize("value", ["2025-02-29", "2026-13-01", "2026-04-31", "2026/11/29"])
def test_parse_date_rejects_invalid_calendar_dates(value):
    with pytest.raises(ValueError):
        parse_date(value)
