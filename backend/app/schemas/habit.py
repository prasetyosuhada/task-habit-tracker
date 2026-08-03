from datetime import datetime
from typing import Any, Optional
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

from app.models.habit import FrequencyType


class HabitBase(BaseModel):
    name: str = Field(..., max_length=255, description="Nama habit, tidak boleh kosong")
    description: Optional[str] = Field(None, description="Deskripsi habit")
    frequency_type: FrequencyType = Field(default=FrequencyType.DAILY, description="Frekuensi habit")
    custom_days: Optional[Any] = Field(None, description="Hari custom jika frequency_type = custom")
    color: Optional[str] = Field(None, max_length=50, description="Kode warna hex atau string")

    @field_validator("name")
    @classmethod
    def validate_name_non_empty(cls, value: str) -> str:
        stripped = value.strip()
        if not stripped:
            raise ValueError("Name must not be empty or whitespace only")
        return stripped

    @model_validator(mode="after")
    def validate_custom_days_if_custom_frequency(self) -> "HabitBase":
        if self.frequency_type == FrequencyType.CUSTOM:
            if not self.custom_days:
                raise ValueError("custom_days is required when frequency_type is custom")
        return self


class HabitCreate(HabitBase):
    pass


class HabitUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=255)
    description: Optional[str] = None
    frequency_type: Optional[FrequencyType] = None
    custom_days: Optional[Any] = None
    color: Optional[str] = Field(None, max_length=50)

    @field_validator("name")
    @classmethod
    def validate_name_if_provided(cls, value: Optional[str]) -> Optional[str]:
        if value is not None:
            stripped = value.strip()
            if not stripped:
                raise ValueError("Name must not be empty or whitespace only")
            return stripped
        return value

    @model_validator(mode="after")
    def validate_custom_days_update(self) -> "HabitUpdate":
        if self.frequency_type == FrequencyType.CUSTOM and not self.custom_days:
            raise ValueError("custom_days is required when frequency_type is custom")
        return self


class HabitResponse(HabitBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
