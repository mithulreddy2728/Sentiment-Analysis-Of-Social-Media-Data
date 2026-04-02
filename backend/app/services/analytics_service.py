from collections import Counter, defaultdict
from datetime import datetime
from typing import Optional

from app.models.social_post import SocialPost
from app.schemas.analytics import (
    AlertItem,
    DashboardResponse,
    DistributionItem,
    EmotionItem,
    FilterParams,
    GeoItem,
    KPIItem,
    KeywordItem,
    TrendPoint,
)
from app.services.text_processing import extract_keywords


class AnalyticsService:
    def build_dashboard(self, posts: list[SocialPost], filters: FilterParams) -> DashboardResponse:
        distribution_counter = Counter(post.sentiment for post in posts)
        distribution = [
            DistributionItem(label="positive", value=distribution_counter.get("positive", 0)),
            DistributionItem(label="negative", value=distribution_counter.get("negative", 0)),
            DistributionItem(label="neutral", value=distribution_counter.get("neutral", 0)),
        ]

        total_posts = max(len(posts), 1)
        average_score = round(sum(post.sentiment_score or 0 for post in posts) / total_posts, 3)
        topic_counter = Counter(post.topic for post in posts)
        kpis = KPIItem(
            positive_ratio=round(distribution_counter.get("positive", 0) / total_posts, 3),
            negative_ratio=round(distribution_counter.get("negative", 0) / total_posts, 3),
            neutral_ratio=round(distribution_counter.get("neutral", 0) / total_posts, 3),
            total_posts=len(posts),
            average_score=average_score,
            top_topic=topic_counter.most_common(1)[0][0] if topic_counter else "N/A",
        )

        grouped: dict[datetime, dict[str, int]] = defaultdict(lambda: {"positive": 0, "negative": 0, "neutral": 0})
        for post in sorted(posts, key=lambda item: item.created_at):
            bucket = post.created_at.replace(minute=0, second=0, microsecond=0)
            grouped[bucket][post.sentiment or "neutral"] += 1
        trend = [
            TrendPoint(
                timestamp=timestamp,
                positive=counts["positive"],
                negative=counts["negative"],
                neutral=counts["neutral"],
            )
            for timestamp, counts in grouped.items()
        ]

        keywords = [KeywordItem(keyword=word, count=count) for word, count in extract_keywords([post.text for post in posts])]
        emotion_counter = Counter(post.emotion for post in posts)
        emotions = [EmotionItem(emotion=emotion, value=count) for emotion, count in emotion_counter.items()]

        geo_counts: dict[str, list[SocialPost]] = defaultdict(list)
        for post in posts:
            if post.geo:
                geo_counts[post.geo].append(post)
        geo_breakdown = []
        for region, region_posts in geo_counts.items():
            positives = len([post for post in region_posts if post.sentiment == "positive"])
            geo_breakdown.append(
                GeoItem(
                    region=region,
                    positive_ratio=round(positives / len(region_posts), 3),
                    sample_size=len(region_posts),
                )
            )
        geo_breakdown.sort(key=lambda item: item.positive_ratio, reverse=True)

        alerts: list[AlertItem] = []
        for point in trend:
            total = point.positive + point.negative + point.neutral
            if total and point.negative / total >= 0.5:
                alerts.append(
                    AlertItem(
                        timestamp=point.timestamp,
                        title="Negative spike detected",
                        severity="high" if point.negative >= 2 else "medium",
                        details=f"{point.negative} negative posts detected in this hour.",
                    )
                )

        return DashboardResponse(
            filters=filters,
            kpis=kpis,
            distribution=distribution,
            trend=trend,
            keywords=keywords,
            emotions=emotions,
            geo_breakdown=geo_breakdown,
            alerts=alerts,
        )
