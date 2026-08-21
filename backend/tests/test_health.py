from app.api import router
from fastapi.testclient import TestClient


def test_health_check(monkeypatch, client: TestClient) -> None:
    monkeypatch.setattr(router, "check_database_health", lambda: True)
    monkeypatch.setattr(router, "check_redis_health", lambda: True)

    response = client.get("/api/health")

    payload = response.json()

    assert response.status_code == 200
    assert payload["status"] == "ok"
    assert payload["service"] == "ai-english-platform-api"
    assert payload["database"] == "ok"
    assert payload["redis"] == "ok"
