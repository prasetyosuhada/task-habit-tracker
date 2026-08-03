from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict, Field, field_validator

from app.models.task import TaskPriority, TaskStatus


class TaskBase(BaseModel):
    title: str = Field(..., max_length=255, description="Judul task, tidak boleh kosong")
    description: Optional[str] = Field(None, description="Deskripsi detail task")
    category: Optional[str] = Field(None, max_length=100, description="Kategori task")
    priority: TaskPriority = Field(default=TaskPriority.MEDIUM, description="Prioritas task")
    status: TaskStatus = Field(default=TaskStatus.TODO, description="Status pengerjaan task")
    deadline: Optional[datetime] = Field(None, description="Tenggat waktu task")

    @field_validator("title")
    @classmethod
    def validate_title_non_empty(cls, value: str) -> str:
        stripped = value.strip()
        if not stripped:
            raise ValueError("Title must not be empty or whitespace only")
        return stripped


class TaskCreate(TaskBase):
    pass


class TaskUpdate(BaseModel):
    title: Optional[str] = Field(None, max_length=255)
    description: Optional[str] = None
    category: Optional[str] = Field(None, max_length=100)
    priority: Optional[TaskPriority] = None
    status: Optional[TaskStatus] = None
    deadline: Optional[datetime] = None

    @field_validator("title")
    @classmethod
    def validate_title_if_provided(cls, value: Optional[str]) -> Optional[str]:
        if value is not None:
            stripped = value.strip()
            if not stripped:
                raise ValueError("Title must not be empty or whitespace only")
            return stripped
        return value


class TaskStatusUpdate(BaseModel):
    status: TaskStatus


class TaskResponse(TaskBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
