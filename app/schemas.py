
from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class RecordCreate(BaseModel):
    title: str
    content: str
    category: str = "note"


class RecordUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    category: Optional[str] = None


class RecordResponse(BaseModel):
    id: int
    title: str
    content: str
    category: str
    created_at: datetime

    class Config:
        from_attributes = True
