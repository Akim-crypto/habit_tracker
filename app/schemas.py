from __future__ import annotations

from datetime import date, datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

Period = Literal["daily", "weekly"]


class HabitCreate(BaseModel):
    name: str = Field(min_length=1, max_length=200)
    description: str | None = Field(default=None, max_length=5000)
    period: Period = "daily"


class HabitOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    description: str | None
    period: Period
    created_at: datetime


class CheckInCreate(BaseModel):
    done_date: date | None = None


class CheckInOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    habit_id: int
    done_date: date
    bucket_date: date
    created_at: datetime


class HabitStatsOut(BaseModel):
    habit_id: int
    period: Period
    streak: int
    total: int
    first_done_date: date | None
    last_done_date: date | None
