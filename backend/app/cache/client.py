from redis import Redis
from redis.connection import ConnectionPool

from app.core.config import settings

connection_pool = ConnectionPool.from_url(settings.redis_url, decode_responses=True)
redis_client = Redis(connection_pool=connection_pool)
