import time
from collections.abc import Awaitable, Callable
from typing import Final
from uuid import uuid4

from fastapi import Request
from fastapi.responses import JSONResponse, Response

from app.core.logging import logger

REQUEST_ID_HEADER: Final = "X-Request-ID"
RequestHandler = Callable[[Request], Awaitable[Response]]


def _request_id_from_header(request: Request) -> str:
    request_id = request.headers.get(REQUEST_ID_HEADER, "").strip()
    if request_id and len(request_id) <= 128 and all(
        character.isalnum() or character in "._-" for character in request_id
    ):
        return request_id

    return str(uuid4())


async def request_logging_middleware(
    request: Request,
    call_next: RequestHandler,
) -> Response:
    request_id = _request_id_from_header(request)
    request.state.request_id = request_id
    started_at = time.perf_counter()

    try:
        response = await call_next(request)
    except Exception as exception:
        response = await internal_server_error_handler(request, exception)

    response.headers[REQUEST_ID_HEADER] = request_id
    elapsed_ms = (time.perf_counter() - started_at) * 1000
    logger.info(
        "%s %s -> %s (%.0fms) request_id=%s",
        request.method,
        request.url.path,
        response.status_code,
        elapsed_ms,
        request_id,
    )
    return response


async def internal_server_error_handler(
    request: Request,
    exception: Exception,
) -> JSONResponse:
    request_id = getattr(request.state, "request_id", str(uuid4()))
    logger.error(
        "Unhandled request error: %s %s request_id=%s error_type=%s",
        request.method,
        request.url.path,
        request_id,
        type(exception).__name__,
    )
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"},
        headers={REQUEST_ID_HEADER: request_id},
    )
