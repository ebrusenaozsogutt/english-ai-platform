from redis.exceptions import RedisError

from app.cache.client import redis_client
from app.core.logging import logger


def check_redis_health() -> bool:
    try:
        return bool(redis_client.ping())
    except RedisError:
        logger.warning("Redis health check failed")
        return False
