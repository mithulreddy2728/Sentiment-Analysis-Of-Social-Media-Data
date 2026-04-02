from fastapi import APIRouter, Query

from app.services.post_repository import post_repository

router = APIRouter(prefix="/posts", tags=["posts"])


@router.get("")
def list_posts(
    topic: str | None = Query(default=None),
    platform: str | None = Query(default=None),
    sentiment: str | None = Query(default=None),
):
    return post_repository.list_posts(topic=topic, platform=platform, sentiment=sentiment)
