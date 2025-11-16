"""OAuth 2.0 authentication for Google Slides API."""

import os
import pickle
from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import InstalledAppFlow
from google.oauth2.credentials import Credentials

# Scopes required for Google Slides API access
SCOPES = [
    'https://www.googleapis.com/auth/presentations',
    'https://www.googleapis.com/auth/drive.file'
]

# File paths for OAuth credentials and tokens
CREDENTIALS_FILE = 'credentials.json'
TOKEN_FILE = 'token.json'


def get_credentials() -> Credentials:
    """
    Get valid Google OAuth 2.0 credentials.

    Handles the OAuth flow:
    1. Check if token.json exists and load cached credentials
    2. If credentials are expired but have refresh token, refresh them
    3. If no valid credentials, run OAuth flow to get new ones
    4. Save credentials to token.json for future use

    Returns:
        Credentials: Valid Google OAuth 2.0 credentials

    Raises:
        FileNotFoundError: If credentials.json is not found
        Exception: If OAuth flow fails
    """
    creds = None

    # Load cached credentials if they exist
    if os.path.exists(TOKEN_FILE):
        with open(TOKEN_FILE, 'rb') as token:
            creds = pickle.load(token)

    # If credentials are invalid or don't exist, refresh or get new ones
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            # Refresh expired credentials
            creds.refresh(Request())
        else:
            # Run OAuth flow to get new credentials
            if not os.path.exists(CREDENTIALS_FILE):
                raise FileNotFoundError(
                    f"{CREDENTIALS_FILE} not found. "
                    "Please download OAuth client credentials from Google Cloud Console."
                )

            flow = InstalledAppFlow.from_client_secrets_file(
                CREDENTIALS_FILE, SCOPES
            )
            creds = flow.run_local_server(port=0)

        # Save credentials for next run
        with open(TOKEN_FILE, 'wb') as token:
            pickle.dump(creds, token)

    return creds
