import pytest
from app.cache import health
from app.cache.client import redis_client
from app.core.config import Settings


def test_redis_url_is_created_from_settings() -> None:
    settings = Settings(
        redis_host="cache.example.test",
        redis_port=6380,
        redis_db=2,
        redis_password="safe password",
    )

    assert settings.redis_url == "redis://:safe%20password@cache.example.test:6380/2"


def test_redis_client_is_available() -> None:
    assert redis_client is not None


def test_redis_health_uses_ping(monkeypatch: pytest.MonkeyPatch) -> None:
    class RedisStub:
        def ping(self) -> bool:
            return True

    monkeypatch.setattr(health, "redis_client", RedisStub())

    assert health.check_redis_health()


@pytest.mark.integration
def test_redis_connection() -> None:
    assert health.check_redis_health()
