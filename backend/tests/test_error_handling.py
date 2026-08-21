import logging

from app.core.http import internal_server_error_handler, request_logging_middleware
from fastapi import FastAPI
from fastapi.testclient import TestClient


def test_unexpected_error_returns_generic_response_without_secrets(caplog) -> None:
    test_app = FastAPI()
    test_app.middleware("http")(request_logging_middleware)
    test_app.add_exception_handler(Exception, internal_server_error_handler)

    @test_app.get("/test-error")
    async def raise_error() -> None:
        raise RuntimeError("POSTGRES_PASSWORD=must-not-leak")

    with caplog.at_level(logging.ERROR, logger="ai_english_platform"):
        with TestClient(test_app, raise_server_exceptions=False) as client:
            response = client.get("/test-error")

    assert response.status_code == 500
    assert response.json() == {"detail": "Internal server error"}
    assert "must-not-leak" not in response.text
    assert "POSTGRES_PASSWORD" not in response.text
    assert "must-not-leak" not in caplog.text
