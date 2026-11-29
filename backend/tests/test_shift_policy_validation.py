import pytest

from app.routes.employees import _shift_policy_minutes


def test_shift_policy_uses_documented_defaults():
    assert _shift_policy_minutes({}) == (10, 480, 240, 480)


def test_shift_policy_accepts_valid_integer_strings():
    assert _shift_policy_minutes({
        "graceMinutes": "5",
        "fullDayMinutes": "450",
        "halfDayMinutes": "225",
        "overtimeAfterMinutes": "480",
    }) == (5, 450, 225, 480)


@pytest.mark.parametrize("data", [
    {"graceMinutes": -1},
    {"fullDayMinutes": 0},
    {"halfDayMinutes": 500, "fullDayMinutes": 480},
    {"overtimeAfterMinutes": -10},
    {"graceMinutes": "not-a-number"},
    {"halfDayMinutes": None},
])
def test_shift_policy_rejects_invalid_values(data):
    with pytest.raises(ValueError):
        _shift_policy_minutes(data)
