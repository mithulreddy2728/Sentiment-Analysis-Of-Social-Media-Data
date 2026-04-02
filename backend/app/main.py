from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import get_settings
from app.routes.analytics import router as analytics_router
from app.routes.health import router as health_router
from app.routes.posts import router as posts_router

settings = get_settings()
app = FastAPI(title=settings.app_name, version=settings.app_version)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router)
app.include_router(posts_router, prefix=settings.api_prefix)
app.include_router(analytics_router, prefix=settings.api_prefix)
