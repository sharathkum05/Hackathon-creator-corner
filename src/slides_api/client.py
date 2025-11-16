"""Google Slides API client wrapper."""

from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from google.oauth2.credentials import Credentials
from .auth import get_credentials


class SlidesClient:
    """
    Wrapper for Google Slides API client.

    Handles authentication and provides access to the Slides service.
    """

    def __init__(self, credentials: Credentials | None = None):
        """
        Initialize the Slides API client.

        Args:
            credentials: Optional Google OAuth 2.0 credentials.
                        If not provided, will use get_credentials().
        """
        if credentials is None:
            credentials = get_credentials()

        self.credentials = credentials
        self.service = build('slides', 'v1', credentials=credentials)

    def get_service(self):
        """
        Get the Google Slides API service object.

        Returns:
            Resource: Google Slides API service object for making API calls
        """
        return self.service


def get_slides_service():
    """
    Convenience function to get an authenticated Slides API service.

    Returns:
        Resource: Google Slides API service object

    Example:
        >>> service = get_slides_service()
        >>> presentation = service.presentations().create(body={'title': 'My Deck'}).execute()
    """
    client = SlidesClient()
    return client.get_service()
