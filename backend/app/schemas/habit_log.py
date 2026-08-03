from datetime import date as date_type, datetime
from pydantic import BaseModel, ConfigDict, Field


class HabitCheckInCreate(BaseModel):
    date: date_type = Field(..., description="Tanggal check-in (format YYYY-MM-DD)")
    completed: bool = Field(default=True, description="Status penyelesaian habit")


class HabitLogCreate(HabitCheckInCreate):
    habit_id: int = Field(..., description="ID habit yang bersangkutan")


class HabitLogResponse(BaseModel):
    id: int
    habit_id: int
    date: date_type
    completed: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
