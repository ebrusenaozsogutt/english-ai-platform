from app.core.http import REQUEST_ID_HEADER
from fastapi.testclient import TestClient


def test_request_id_is_generated_for_requests(client: TestClient) -> None:
    response = client.get("/unknown-route")

    assert response.status_code == 404
    assert response.headers[REQUEST_ID_HEADER]


def test_client_request_id_is_preserved(client: TestClient) -> None:
    request_id = "client-request-123"

    response = client.get(
        "/unknown-route",
        headers={REQUEST_ID_HEADER: request_id},
    )

    assert response.status_code == 404
    assert response.headers[REQUEST_ID_HEADER] == request_id
