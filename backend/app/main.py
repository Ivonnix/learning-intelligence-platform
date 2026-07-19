from contextlib import asynccontextmanager
from typing import AsyncGenerator

import structlog
from fastapi import FastAPI

from app.api.v1.router import api_router
from app.config.settings import settings
from app.core.logging import configure_logging
from app.core.redis import close_redis
from app.database.session import engine
from app.middleware.exception_handler import register_exception_handlers
from app.middleware.request_id import RequestIdMiddleware

# Pre-configure logging immediately upon module import
configure_logging()

logger = structlog.get_logger(__name__)


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncGenerator[None, None]:
    """Manages application startup and shutdown procedures."""
    await logger.ainfo(
        "Initializing application startup",
        app_name=settings.APP_NAME,
        version=settings.APP_VERSION,
        environment=settings.ENV,
    )

    yield

    await logger.ainfo("Executing application shutdown cleanup")
    # Clean up Redis connections
    await close_redis()
    # Clean up SQLAlchemy database connections
    await engine.dispose()
    await logger.ainfo("Application shutdown sequence complete")


def create_app() -> FastAPI:
    """FastAPI Application Factory.

    Returns:
        FastAPI: The configured FastAPI application instance.
    """
    # Disable automated OpenAPI docs in non-debug settings for security
    app = FastAPI(
        title=settings.APP_NAME,
        version=settings.APP_VERSION,
        lifespan=lifespan,
        docs_url="/docs" if settings.DEBUG else None,
        redoc_url="/redoc" if settings.DEBUG else None,
    )

    # Register Middlewares
    # (note: Starlette/FastAPI processes them in reverse order of addition)
    app.add_middleware(RequestIdMiddleware)

    # Register Global Exception Handlers
    register_exception_handlers(app)

    # Register Versioned Routers
    app.include_router(api_router, prefix="/api/v1")

    return app


# Module-level instance for ASGI servers like Uvicorn
app = create_app()
