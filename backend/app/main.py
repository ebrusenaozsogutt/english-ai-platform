from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.router import api_router
from app.core.config import settings
from app.core.http import internal_server_error_handler, request_logging_middleware
from app.core.logging import configure_logging, logger


@asynccontextmanager
async def lifespan(_: FastAPI):
    configure_logging(settings.log_level)
    logger.info("Starting AI English Platform API in %s environment", settings.app_env)
    yield


app = FastAPI(
    title="AI English Platform API",
    version="0.1.0",
    description="Backend API for the AI English learning and exam preparation platform",
    lifespan=lifespan,
)

app.middleware("http")(request_logging_middleware)
app.add_exception_handler(Exception, internal_server_error_handler)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_web_origins,
    allow_credentials=False,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=["Content-Type", "Authorization"],
)

app.include_router(api_router, prefix="/api")


@app.get("/", tags=["root"])
async def root() -> dict[str, str]:
    return {"name": "AI English Platform API", "docs": "/docs"}
