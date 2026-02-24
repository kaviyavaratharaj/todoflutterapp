from datetime import datetime
from pydantic import BaseModel, Field


class ScheduleCreate(BaseModel):
    video_id: int
    device_ids: list[int] = Field(min_length=1)
    start_time: datetime
    end_time: datetime
    priority: int = 0


class ScheduleOut(BaseModel):
    id: int
    video_id: int
    device_id: int
    start_time: datetime
    end_time: datetime
    priority: int

    class Config:
        from_attributes = True
