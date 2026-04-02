from typing import Optional

from app.models.social_post import SocialPost
from app.schemas.analytics import FilterParams
from app.services.analytics_service import AnalyticsService
from app.services.collectors import get_collectors
from app.services.sentiment_engine import get_sentiment_engine
from app.services.text_processing import clean_text, extract_keywords


class PostRepository:
    def __init__(self) -> None:
        self.collectors = get_collectors()
        self.sentiment_engine = get_sentiment_engine()
        self.analytics_service = AnalyticsService()

    def _enrich(self, posts: list[SocialPost]) -> list[SocialPost]:
        for post in posts:
            cleaned = clean_text(post.text)
            sentiment, score = self.sentiment_engine.analyze(cleaned)
            post.cleaned_text = cleaned
            post.sentiment = sentiment
            post.sentiment_score = score
            post.emotion = self.sentiment_engine.detect_emotion(cleaned)
            post.keywords = [word for word, _ in extract_keywords([post.text], limit=4)]
        return posts

    def list_posts(
        self,
        topic: Optional[str] = None,
        platform: Optional[str] = None,
        sentiment: Optional[str] = None,
    ) -> list[SocialPost]:
        posts: list[SocialPost] = []
        for collector in self.collectors:
            if platform and collector.platform != platform:
                continue
            posts.extend(list(collector.fetch(topic=topic)))
        enriched = self._enrich(posts)
        if sentiment:
            enriched = [post for post in enriched if post.sentiment == sentiment]
        return sorted(enriched, key=lambda item: item.created_at, reverse=True)

    def dashboard(
        self,
        topic: Optional[str] = None,
        platform: Optional[str] = None,
        sentiment: Optional[str] = None,
    ):
        filters = FilterParams(topic=topic, platform=platform, sentiment=sentiment)
        posts = self.list_posts(topic=topic, platform=platform, sentiment=sentiment)
        return self.analytics_service.build_dashboard(posts, filters)


post_repository = PostRepository()
