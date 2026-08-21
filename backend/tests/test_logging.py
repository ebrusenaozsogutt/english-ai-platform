import logging

from app.core.logging import LOG_FORMAT, resolve_log_level
from fastapi.testclient import TestClient


def test_development_log_format_and_level_resolution() -> None:
    assert "%(asctime)s" in LOG_FORMAT
    assert "%(levelname)s" in LOG_FORMAT
    assert "%(name)s" in LOG_FORMAT
    assert "%(message)s" in LOG_FORMAT
    assert resolve_log_level("debug") == logging.DEBUG


def test_request_logging_excludes_sensitive_headers(caplog, client: TestClient) -> None:
    with caplog.at_level(logging.INFO, logger="ai_english_platform"):
        response = client.get(
            "/unknown-route",
            headers={
                "Authorization": "Bearer must-not-be-logged",
                "Cookie": "session=must-not-be-logged",
            },
        )

    assert response.status_code == 404
    assert "GET /unknown-route -> 404" in caplog.text
    assert "must-not-be-logged" not in caplog.text
