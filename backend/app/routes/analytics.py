import asyncio
import json
from datetime import datetime, timezone

from fastapi import APIRouter, Query
from fastapi.responses import StreamingResponse

from app.services.post_repository import post_repository

router = APIRouter(prefix="/analytics", tags=["analytics"])


@router.get("/dashboard")
def dashboard(
    topic: str | None = Query(default=None),
    platform: str | None = Query(default=None),
    sentiment: str | None = Query(default=None),
):
    return post_repository.dashboard(topic=topic, platform=platform, sentiment=sentiment)


@router.get("/stream")
async def stream(topic: str | None = Query(default=None)):
    async def event_generator():
        while True:
            dashboard = post_repository.dashboard(topic=topic)
            payload = {
                "type": "sentiment_update",
                "message": f"Live sentiment pulse for {topic or 'all topics'}",
                "payload": {
                    "timestamp": datetime.now(timezone.utc).isoformat(),
                    "positive_ratio": dashboard.kpis.positive_ratio,
                    "negative_ratio": dashboard.kpis.negative_ratio,
                    "total_posts": dashboard.kpis.total_posts,
                    "top_keyword": dashboard.keywords[0].keyword if dashboard.keywords else None,
                },
            }
            yield f"data: {json.dumps(payload)}\n\n"
            await asyncio.sleep(5)

    return StreamingResponse(event_generator(), media_type="text/event-stream")
