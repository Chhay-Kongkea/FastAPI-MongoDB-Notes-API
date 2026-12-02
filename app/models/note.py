
from datetime import datetime, timezone

from beanie import Document
from pydantic import Field
from pymongo import IndexModel


class Note(Document):
    title: str = Field(min_length=3, max_length=100)
    content: str = Field(min_length=5, max_length=2000)
    category: str = Field(min_length=2, max_length=50)
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    class Settings:
        name = "notes"
        indexes = [
            IndexModel(
                [("title", "text"), ("content", "text")],
                name="notes_text_index",
            )
        ]
