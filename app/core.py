from __future__ import annotations

from datetime import date, timedelta
from typing import List, Literal

Period = Literal["daily", "weekly"]


def calculate_streak(dates: List[date], period: Period) -> int:
    """
    Текущий streak считается ДО последней даты выполнения (а не "до сегодня").

    dates:
      - список дат (порядок не важен, дубликаты допускаются)
    period:
      - "daily" или "weekly"
    """
    if not dates:
        return 0

    unique_dates = sorted(set(dates))

    if period == "daily":
        return _calculate_daily_streak(unique_dates)
    if period == "weekly":
        return _calculate_weekly_streak(unique_dates)

    raise ValueError(f"Unknown period: {period!r}")


def _calculate_daily_streak(dates: List[date]) -> int:
    if not dates:
        return 0

    streak = 1
    current = dates[-1]

    for prev in reversed(dates[:-1]):
        delta = (current - prev).days
        if delta == 1:
            streak += 1
            current = prev
        elif delta > 1:
            break

    return streak


def _calculate_weekly_streak(dates: List[date]) -> int:
    if not dates:
        return 0

    # Нормализуем даты к началу недели (понедельник)
    week_starts = {d - timedelta(days=d.weekday()) for d in dates}
    sorted_weeks = sorted(week_starts)

    streak = 1
    current = sorted_weeks[-1]

    for prev in reversed(sorted_weeks[:-1]):
        delta_days = (current - prev).days
        if delta_days == 7:
            streak += 1
            current = prev
        elif delta_days > 7:
            break

    return streak
