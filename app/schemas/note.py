
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class NoteCreate(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    content: str = Field(min_length=5, max_length=2000)
    category: str = Field(min_length=2, max_length=50)


class NoteResponse(BaseModel):
    id: str
    title: str
    content: str
    category: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class CategoryStat(BaseModel):
    category: str
    count: int


class NoteStatsResponse(BaseModel):
    total_notes: int
    categories: list[CategoryStat]
