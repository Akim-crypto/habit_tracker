import pytest
from datetime import date

from core import calculate_streak


@pytest.mark.parametrize(
    "dates,expected",
    [
        # Пустой список -> 0
        ([], 0),
        # Один день -> 1
        ([date(2025, 12, 14)], 1),
        # 3 дня подряд -> 3
        ([date(2025, 12, 12), date(2025, 12, 13), date(2025, 12, 14)], 3),
        # Есть пропуск (12, 14) -> стрик только по последней дате = 1
        ([date(2025, 12, 12), date(2025, 12, 14)], 1),
        # Дубликаты и неотсортировано (12, 13, 14 + дубликат) -> 3
        ([date(2025, 12, 14), date(2025, 12, 13), date(2025, 12, 13), date(2025, 12, 12)], 3),
    ],
)
def test_calculate_streak_daily(dates, expected):
    assert calculate_streak(dates, "daily") == expected


@pytest.mark.parametrize(
    "dates,expected",
    [
        # В одной неделе несколько отметок -> это всё равно 1 неделя стрика
        ([date(2025, 12, 8), date(2025, 12, 10), date(2025, 12, 14)], 1),
        # Две подряд недели (неделя 12-01 и неделя 12-08) -> 2
        ([date(2025, 12, 2), date(2025, 12, 8)], 2),
        # Три подряд недели -> 3
        ([date(2025, 11, 25), date(2025, 12, 2), date(2025, 12, 9)], 3),
        # Пропуск недели (11-25 и 12-09) -> только последняя неделя = 1
        ([date(2025, 11, 25), date(2025, 12, 9)], 1),
        # Дубликаты и неотсортировано, но недели подряд -> 2
        ([date(2025, 12, 8), date(2025, 12, 8), date(2025, 12, 2)], 2),
    ],
)
def test_calculate_streak_weekly(dates, expected):
    assert calculate_streak(dates, "weekly") == expected


def test_calculate_streak_invalid_period_raises():
    with pytest.raises(ValueError):
        calculate_streak([date(2025, 12, 14)], "monthly")  # type: ignore[arg-type]
