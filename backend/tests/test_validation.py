from datetime import date, datetime

import pytest

from app.utils.validation import parse_date, parse_datetime


def test_parse_date_accepts_iso_date():
    assert parse_date("2026-11-29") == date(2026, 11, 29)


@pytest.mark.parametrize("value", ["", "29-11-2026", "not-a-date", None])
def test_parse_date_rejects_invalid_values(value):
    with pytest.raises(ValueError, match="ISO formatted"):
        parse_date(value, "startDate")


def test_parse_datetime_accepts_iso_timestamp_and_z_suffix():
    assert parse_datetime("2026-11-29T09:30:00Z") == datetime(2026, 11, 29, 9, 30)


@pytest.mark.parametrize("value", ["", "tomorrow", None, 123])
def test_parse_datetime_rejects_invalid_values(value):
    with pytest.raises(ValueError, match="ISO timestamp"):
        parse_datetime(value, "checkIn")
