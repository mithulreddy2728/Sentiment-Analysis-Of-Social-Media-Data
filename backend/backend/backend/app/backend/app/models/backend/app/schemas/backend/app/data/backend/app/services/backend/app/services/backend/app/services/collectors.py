from abc import ABC, abstractmethod
from typing import Iterable, Optional

from app.core.config import get_settings
from app.data.sample_posts import generate_sample_posts
from app.models.social_post import Platform, SocialPost


class BaseCollector(ABC):
    platform: Platform

    @abstractmethod
    def fetch(self, topic: Optional[str] = None) -> Iterable[SocialPost]:
        raise NotImplementedError


class DemoCollector(BaseCollector):
    def __init__(self, platform: Platform) -> None:
        self.platform = platform

    def fetch(self, topic: Optional[str] = None) -> Iterable[SocialPost]:
        posts = [post for post in generate_sample_posts() if post.platform == self.platform]
        if topic:
            lowered = topic.lower()
            posts = [
                post
                for post in posts
                if lowered in post.topic.lower()
                or any(lowered in hashtag.lower() for hashtag in post.hashtags)
            ]
        return posts


def get_collectors() -> list[BaseCollector]:
    settings = get_settings()
    platforms: list[Platform] = ["twitter", "reddit", "youtube"]
    if settings.demo_mode:
        return [DemoCollector(platform) for platform in platforms]
    return [DemoCollector(platform) for platform in platforms]
