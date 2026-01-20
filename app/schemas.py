from datetime import datetime

from pydantic import BaseModel, Field


class Verse(BaseModel):
    reference: str
    text: str
    book: str
    chapter: int
    verse: int


class TopicVersesResponse(BaseModel):
    topic: str
    version: str
    queries: list[str]
    count: int
    verses: list[Verse]


class FavoriteCreate(BaseModel):
    topic: str
    version: str = Field(default="rv1960")
    reference: str
    text: str


class Favorite(BaseModel):
    id: str
    created_at: datetime
    topic: str
    version: str
    reference: str
    text: str
