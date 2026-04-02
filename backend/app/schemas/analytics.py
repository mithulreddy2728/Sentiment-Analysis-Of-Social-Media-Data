from datetime import datetime
from typing import Literal, Optional

from pydantic import BaseModel, Field

from app.models.social_post import EmotionLabel, Platform, SentimentLabel


class FilterParams(BaseModel):
    topic: Optional[str] = None
    platform: Optional[Platform] = None
    sentiment: Optional[SentimentLabel] = None


class DistributionItem(BaseModel):
    label: SentimentLabel
    value: int


class TrendPoint(BaseModel):
    timestamp: datetime
    positive: int
    negative: int
    neutral: int


class KeywordItem(BaseModel):
    keyword: str
    count: int


class EmotionItem(BaseModel):
    emotion: EmotionLabel
    value: int


class GeoItem(BaseModel):
    region: str
    positive_ratio: float
    sample_size: int


class AlertItem(BaseModel):
    timestamp: datetime
    title: str
    severity: Literal["low", "medium", "high"]
    details: str


class KPIItem(BaseModel):
    positive_ratio: float
    negative_ratio: float
    neutral_ratio: float
    total_posts: int
    average_score: float
    top_topic: str


class DashboardResponse(BaseModel):
    filters: FilterParams
    kpis: KPIItem
    distribution: list[DistributionItem]
    trend: list[TrendPoint]
    keywords: list[KeywordItem]
    emotions: list[EmotionItem]
    geo_breakdown: list[GeoItem]
    alerts: list[AlertItem]


class StreamEvent(BaseModel):
    type: Literal["sentiment_update"]
    message: str
    payload: dict = Field(default_factory=dict)
