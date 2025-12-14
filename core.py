from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, datetime, timedelta
from typing import Literal, List

Period = Literal["daily","weekly"]

@dataclass
class Habit:
    id:int
    name:str
    description: str | None = None
    period:Period = "daily"
    created_at: datetime = field(default_factory=datetime.utcnow)


@dataclass
class CheckIn:
    habit_id:int
    done_date:date

def calculate_streak(dates:List[date],period: Period) -> int:
    if not dates:
        return 0 
    
    unique_dates = sorted(set(dates))

    if period == "daily":
        return _calculate_daily_streak(unique_dates)
    elif period == "weekly":
        return _calculate_weekly_streak(unique_dates)
    else:
        raise ValueError(f"Unknown period {period!r}")
    
def _calculate_daily_streak(dates: List[date]) -> int:

    if not dates:
        return 0
    
    streak = 1 
    current = dates[-1]

    for prev in reversed(dates[:-1]):
        delta = (current - prev).days

        if delta == 1 :
            streak += 1 
            current = prev
        elif delta <= 0:
            continue
        else:
            break
    return streak


def _calculate_weekly_streak(dates: List[date]) -> int:
    if not dates:
        return 0
    
    week_starts = {
        d-timedelta(days=d.weekday())
        for d in dates
    }
    sorted_weeks = sorted(week_starts)
    if not sorted_weeks:
        return 0
    streak = 1 
    current = sorted_weeks[-1]

    for prev in reversed(sorted_weeks[:-1]):
        delta_days = (current - prev).days
        if delta_days == 7:
            streak += 1 
            current = prev
        elif delta_days <= 0:
            continue
        else:
            break

    return streak