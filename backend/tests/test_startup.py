import pytest
from fastapi import FastAPI
from httpx import AsyncClient

from app.main import app, create_app


def test_app_instance() -> None:
    """Verifies that the default app is initialized with correct metadata."""
    assert isinstance(app, FastAPI)
    assert app.title == "Learning Intelligence Platform"
    assert app.version == "0.1.0"


def test_app_factory() -> None:
    """Verifies that the application factory successfully creates instances."""
    new_app = create_app()
    assert isinstance(new_app, FastAPI)
    assert new_app.title == "Learning Intelligence Platform"


@pytest.mark.asyncio()
async def test_request_id_middleware_injects_header(client: AsyncClient) -> None:
    """Verifies that RequestIdMiddleware generates and injects headers."""
    response = await client.get("/api/v1/health")
    assert response.status_code == 200
    assert "X-Request-ID" in response.headers
    assert len(response.headers["X-Request-ID"]) > 0
