from fastapi import APIRouter

from app.config.settings import settings
from app.schemas.health import HealthResponse

router = APIRouter()


@router.get("/health", response_model=HealthResponse)
async def get_health() -> HealthResponse:
    """Health check endpoint.

    Returns:
        HealthResponse: The application health status and version.
    """
    return HealthResponse(status="healthy", version=settings.APP_VERSION)
