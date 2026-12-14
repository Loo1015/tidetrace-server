from fastapi import FastAPI

from app.api.health import router as health_router
from app.core.config import settings

app = FastAPI(
    title="Tidetrace API",
    version="0.2.0",
    description="汐迹 · Tidetrace 云端同步、SHA-256 媒体与双 Agent 后端服务",
    docs_url="/api/docs" if settings.app_env != "production" else None,
    redoc_url=None,
)

app.include_router(health_router)
