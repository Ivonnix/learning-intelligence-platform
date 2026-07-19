from typing import Any, Dict, Optional


class AppError(Exception):
    """Base exception class for all application-specific errors.

    Attributes:
        message: A descriptive error message.
        status_code: Suggested HTTP status code for this error.
        details: Optional dictionary containing extra contextual details.
    """

    def __init__(
        self,
        message: str,
        status_code: int = 500,
        details: Optional[Dict[str, Any]] = None,
    ) -> None:
        super().__init__(message)
        self.message = message
        self.status_code = status_code
        self.details = details or {}


class ValidationError(AppError):
    """Exception raised when validation of request parameters or inputs fails."""

    def __init__(
        self,
        message: str,
        details: Optional[Dict[str, Any]] = None,
    ) -> None:
        super().__init__(message, status_code=400, details=details)


class InfrastructureError(AppError):
    """Exception raised when infrastructure components (DB, Redis, etc.) fail."""

    def __init__(
        self,
        message: str,
        status_code: int = 500,
        details: Optional[Dict[str, Any]] = None,
    ) -> None:
        super().__init__(message, status_code=status_code, details=details)


class ConfigurationError(AppError):
    """Exception raised when application setup or configuration is invalid."""

    def __init__(
        self,
        message: str,
        details: Optional[Dict[str, Any]] = None,
    ) -> None:
        super().__init__(message, status_code=500, details=details)
