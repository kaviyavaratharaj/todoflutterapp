from datetime import datetime
from pydantic import BaseModel


class VideoOut(BaseModel):
    id: int
    title: str
    file_path: str
    mime_type: str
    created_at: datetime

    class Config:
        from_attributes = True
