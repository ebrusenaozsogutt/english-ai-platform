from fastapi import APIRouter

from app.cache.health import check_redis_health
from app.core.config import settings
from app.db.health import check_database_health

api_router = APIRouter()


@api_router.get("/health", tags=["health"])
async def health_check() -> dict[str, str]:
    database_status = "ok" if check_database_health() else "unavailable"
    redis_status = "ok" if check_redis_health() else "unavailable"
    status = (
        "ok"
        if database_status == "ok" and redis_status == "ok"
        else "degraded"
    )

    return {
        "status": status,
        "service": "ai-english-platform-api",
        "environment": settings.app_env,
        "database": database_status,
        "redis": redis_status,
    }
