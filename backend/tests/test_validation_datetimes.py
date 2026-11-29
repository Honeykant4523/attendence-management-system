from datetime import datetime

import pytest

from app.utils.validation import parse_datetime


def test_parse_datetime_normalizes_utc_suffix_to_naive_utc_value():
    assert parse_datetime("2026-11-29T10:15:00Z") == datetime(2026, 11, 29, 10, 15)


def test_parse_datetime_accepts_offset_timestamp():
    value = parse_datetime("2026-11-29T10:15:00+05:30")
    assert value == datetime(2026, 11, 29, 10, 15)


@pytest.mark.parametrize("value", ["not-a-timestamp", "2026-02-30T10:00:00", "", None, 42])
def test_parse_datetime_rejects_invalid_input(value):
    with pytest.raises(ValueError, match="ISO timestamp"):
        parse_datetime(value)
