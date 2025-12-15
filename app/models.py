from __future__ import annotations

from sqlalchemy import (
    Column,
    Date,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
    UniqueConstraint,
    func,
)
from sqlalchemy.orm import relationship

from app.db import Base


class Habit(Base):
    __tablename__ = "habits"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    period = Column(String(10), nullable=False)  # "daily" | "weekly"
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    checkins = relationship(
        "CheckIn",
        back_populates="habit",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )


class CheckIn(Base):
    """
    done_date   - фактическая дата отметки (можно хранить "как пришло")
    bucket_date - нормализованная дата для уникальности:
      - daily  -> bucket_date = done_date
      - weekly -> bucket_date = понедельник недели done_date
    """
    __tablename__ = "checkins"
    __table_args__ = (
        UniqueConstraint("habit_id", "bucket_date", name="uq_checkins_habit_bucket"),
    )

    id = Column(Integer, primary_key=True, index=True)
    habit_id = Column(Integer, ForeignKey("habits.id", ondelete="CASCADE"), nullable=False)

    done_date = Column(Date, nullable=False)
    bucket_date = Column(Date, nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    habit = relationship("Habit", back_populates="checkins")
