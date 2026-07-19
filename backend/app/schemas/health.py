from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    """Pydantic schema representing the health check response."""

    status: str = Field(
        default="healthy", description="Overall health status of the API."
    )
    version: str = Field(..., description="Current version of the application.")
