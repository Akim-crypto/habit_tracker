import pytest
from datetime import date

from app.core import calculate_streak


@pytest.mark.parametrize(
    "dates,expected",
    [
        ([], 0),
        ([date(2025, 12, 14)], 1),
        ([date(2025, 12, 12), date(2025, 12, 13), date(2025, 12, 14)], 3),
        ([date(2025, 12, 12), date(2025, 12, 14)], 1),
        ([date(2025, 12, 14), date(2025, 12, 13), date(2025, 12, 13), date(2025, 12, 12)], 3),
    ],
)
def test_calculate_streak_daily(dates, expected):
    assert calculate_streak(dates, "daily") == expected


@pytest.mark.parametrize(
    "dates,expected",
    [
        ([date(2025, 12, 8), date(2025, 12, 10), date(2025, 12, 14)], 1),
        ([date(2025, 12, 2), date(2025, 12, 8)], 2),
        ([date(2025, 11, 25), date(2025, 12, 2), date(2025, 12, 9)], 3),
        ([date(2025, 11, 25), date(2025, 12, 9)], 1),
        ([date(2025, 12, 8), date(2025, 12, 8), date(2025, 12, 2)], 2),
    ],
)
def test_calculate_streak_weekly(dates, expected):
    assert calculate_streak(dates, "weekly") == expected


def test_calculate_streak_invalid_period_raises():
    with pytest.raises(ValueError):
        calculate_streak([date(2025, 12, 14)], "monthly")  # type: ignore[arg-type]
