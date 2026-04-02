from datetime import datetime
from typing import Literal, Optional

from pydantic import BaseModel, Field


Platform = Literal["twitter", "reddit", "youtube"]
SentimentLabel = Literal["positive", "negative", "neutral"]
EmotionLabel = Literal["joy", "anger", "sadness", "fear", "surprise", "neutral"]


class SocialPost(BaseModel):
    id: str
    platform: Platform
    author: str
    text: str
    created_at: datetime
    topic: str
    hashtags: list[str] = Field(default_factory=list)
    geo: Optional[str] = None
    likes: int = 0
    comments: int = 0
    shares: int = 0
    sentiment: Optional[SentimentLabel] = None
    sentiment_score: Optional[float] = None
    emotion: Optional[EmotionLabel] = None
    keywords: list[str] = Field(default_factory=list)
    cleaned_text: Optional[str] = None
