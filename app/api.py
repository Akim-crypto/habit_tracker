from __future__ import annotations

from datetime import date, timedelta

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core import calculate_streak
from app.db import get_db
from app.models import CheckIn, Habit
from app.schemas import CheckInCreate, CheckInOut, HabitCreate, HabitOut, HabitStatsOut

router = APIRouter()


def _get_habit_or_404(db: Session, habit_id: int) -> Habit:
    habit = db.query(Habit).filter(Habit.id == habit_id).first()
    if not habit:
        raise HTTPException(status_code=404, detail="Habit not found")
    return habit


def _bucket_date_for(habit_period: str, done: date) -> date:
    if habit_period == "daily":
        return done
    if habit_period == "weekly":
        return done - timedelta(days=done.weekday())
    raise HTTPException(status_code=400, detail="Invalid habit period in DB")


@router.post("/habits", response_model=HabitOut, status_code=status.HTTP_201_CREATED)
def create_habit(payload: HabitCreate, db: Session = Depends(get_db)):
    habit = Habit(
        name=payload.name,
        description=payload.description,
        period=payload.period,
    )
    db.add(habit)
    db.commit()
    db.refresh(habit)
    return habit


@router.get("/habits", response_model=list[HabitOut])
def list_habits(db: Session = Depends(get_db)):
    return db.query(Habit).order_by(Habit.id.asc()).all()


@router.get("/habits/{habit_id}", response_model=HabitOut)
def get_habit(habit_id: int, db: Session = Depends(get_db)):
    return _get_habit_or_404(db, habit_id)


@router.post("/habits/{habit_id}/checkins", response_model=CheckInOut, status_code=status.HTTP_201_CREATED)
def create_checkin(habit_id: int, payload: CheckInCreate, db: Session = Depends(get_db)):
    habit = _get_habit_or_404(db, habit_id)

    done = payload.done_date or date.today()
    bucket = _bucket_date_for(habit.period, done)

    exists = (
        db.query(CheckIn)
        .filter(CheckIn.habit_id == habit.id)
        .filter(CheckIn.bucket_date == bucket)
        .first()
    )
    if exists:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Check-in already exists for this day/week",
        )

    checkin = CheckIn(habit_id=habit.id, done_date=done, bucket_date=bucket)
    db.add(checkin)
    db.commit()
    db.refresh(checkin)
    return checkin


@router.get("/habits/{habit_id}/stats", response_model=HabitStatsOut)
def habit_stats(habit_id: int, db: Session = Depends(get_db)):
    habit = _get_habit_or_404(db, habit_id)

    bucket_dates = (
        db.query(CheckIn.bucket_date)
        .filter(CheckIn.habit_id == habit.id)
        .order_by(CheckIn.bucket_date.asc())
        .all()
    )
    dates = [row[0] for row in bucket_dates]

    total = len(dates)
    if total == 0:
        return HabitStatsOut(
            habit_id=habit.id,
            period=habit.period,
            streak=0,
            total=0,
            first_done_date=None,
            last_done_date=None,
        )

    return HabitStatsOut(
        habit_id=habit.id,
        period=habit.period,
        streak=calculate_streak(dates, habit.period),
        total=total,
        first_done_date=dates[0],
        last_done_date=dates[-1],
    )
