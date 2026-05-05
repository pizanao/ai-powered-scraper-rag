from datetime import datetime
from pydantic import BaseModel, Field


class RawPage(BaseModel):
    url: str
    title: str
    body: str
    captured_at: datetime = Field(default_factory=datetime.utcnow)


class EnrichedRecord(BaseModel):
    url: str
    title: str
    summary: str
    category: str
    keywords: list[str]
    risk_flags: list[str]
    confidence: float = Field(ge=0, le=1)


class Answer(BaseModel):
    question: str
    answer: str
    sources: list[str]
