from fastapi import APIRouter

from app.core.config import settings
from app.schemas.health import HealthResponse

router = APIRouter(prefix="/api", tags=["system"])


@router.get("/health", response_model=HealthResponse)
async def health_check() -> HealthResponse:
    """服务存活探针，供 Docker / Nginx / 自托管监控健康检查使用。"""
    return HealthResponse(
        status="ok",
        service="tidetrace-api",
        env=settings.app_env,
        registration_mode=settings.registration_mode,
    )
