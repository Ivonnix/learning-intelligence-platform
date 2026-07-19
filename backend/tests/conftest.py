# ruff: noqa: E402
import asyncio
from typing import AsyncGenerator, Generator
from unittest.mock import AsyncMock, MagicMock

import pytest

# 1. Mock the SQLAlchemy async engine creation before any app modules are loaded.
# This prevents SQLAlchemy from attempting to load the 'asyncpg' driver during
# unit tests, ensuring unit test isolation as per standard guidelines.
mock_engine = MagicMock()
mock_engine.dispose = AsyncMock()

import sqlalchemy.ext.asyncio

sqlalchemy.ext.asyncio.create_async_engine = MagicMock(return_value=mock_engine)

from httpx import ASGITransport, AsyncClient

from app.main import app


@pytest.fixture(scope="session")
def event_loop() -> Generator[asyncio.AbstractEventLoop, None, None]:
    """Creates a session-scoped event loop for async tests."""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture()
async def client() -> AsyncGenerator[AsyncClient, None]:
    """Provides an asynchronous HTTP test client for the FastAPI application."""
    async with AsyncClient(
        transport=ASGITransport(app=app), base_url="http://test"
    ) as ac:
        yield ac
