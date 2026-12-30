from pydantic import BaseModel, ConfigDict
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
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    content: str
    category: str
    created_at: datetime
