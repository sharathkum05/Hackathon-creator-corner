"""LangGraph tools for Google Slides operations."""

from pydantic import BaseModel, Field
from googleapiclient.errors import HttpError


class ToolResult(BaseModel):
    """
    Standardized tool execution result.

    All tools return this structure for consistent error handling
    and to provide the agent with structured feedback.

    Attributes:
        success: Whether the operation succeeded
        message: Human-readable result description
        data: Additional data (presentation ID, URLs, etc.)
        error: Error message if success=False
        error_code: Error code for programmatic handling
    """
    success: bool = Field(description="Whether the operation succeeded")
    message: str = Field(description="Human-readable result description")
    data: dict | None = Field(
        default=None,
        description="Additional data (presentation ID, URLs, etc.)"
    )
    error: str | None = Field(
        default=None,
        description="Error message if success=False"
    )
    error_code: str | None = Field(
        default=None,
        description="Error code for programmatic handling (e.g., 'AUTH_FAILED', 'RATE_LIMIT')"
    )


def handle_api_error(error: Exception) -> ToolResult:
    """
    Convert Google API errors to standardized ToolResult format.

    Args:
        error: Exception raised during API call

    Returns:
        ToolResult with error information

    Error codes:
        - AUTH_FAILED: OAuth token invalid or expired
        - RATE_LIMIT: Google API quota exceeded
        - NOT_FOUND: Presentation or resource not found
        - INVALID_REQUEST: Malformed request
        - NETWORK_ERROR: Network connectivity issue
        - UNKNOWN_ERROR: Unexpected error
    """
    if isinstance(error, HttpError):
        status_code = error.resp.status

        # Map HTTP status codes to error codes
        if status_code == 401:
            error_code = "AUTH_FAILED"
            message = "Authentication failed. Please re-authenticate."
        elif status_code == 403:
            error_code = "AUTH_FAILED"
            message = "Access forbidden. Check OAuth scopes and permissions."
        elif status_code == 404:
            error_code = "NOT_FOUND"
            message = "Presentation or resource not found."
        elif status_code == 429:
            error_code = "RATE_LIMIT"
            message = "API rate limit exceeded. Please try again later."
        elif status_code >= 400 and status_code < 500:
            error_code = "INVALID_REQUEST"
            message = f"Invalid request: {str(error)}"
        else:
            error_code = "UNKNOWN_ERROR"
            message = f"API error: {str(error)}"

        return ToolResult(
            success=False,
            message=message,
            error=str(error),
            error_code=error_code
        )

    # Handle other exceptions
    return ToolResult(
        success=False,
        message=f"Unexpected error: {str(error)}",
        error=str(error),
        error_code="UNKNOWN_ERROR"
    )
