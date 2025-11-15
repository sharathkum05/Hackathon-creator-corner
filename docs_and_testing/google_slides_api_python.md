### Install Google Slides API Python Client (pip)

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=de

This command installs or upgrades the Google Slides API client library for Python using pip, the preferred package manager. This ensures you have the latest version for your Python projects.

```bash
pip install --upgrade google-api-python-client
```

--------------------------------

### Run Python Sample - Command Line

Source: https://developers.google.com/workspace/slides/api/quickstart/python_hl=ko

This command executes the Python quickstart script from the terminal. It assumes the script is saved as 'quickstart.py' and requires Python 3 to be installed.

```bash
python3 quickstart.py

```

--------------------------------

### Install Google Client Library for Python

Source: https://developers.google.com/workspace/slides/api/quickstart/python_hl=fa

Installs the necessary Google client libraries for Python, including google-api-python-client, google-auth-httplib2, and google-auth-oauthlib. These libraries are essential for interacting with Google APIs.

```bash
pip install --upgrade google-api-python-client google-auth-httplib2 google-auth-oauthlib
```

--------------------------------

### Python Quickstart for Google Slides API

Source: https://developers.google.com/workspace/slides/api/quickstart/python

This snippet demonstrates how to set up and authenticate a Python application to use the Google Slides API. It requires the `google-api-python-client` and `google-auth-httplib2` libraries, and assumes you have client secrets configured. The output is a confirmation that the API is accessible.

```python
from __future__ import print_function

import os.path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# If modifying these scopes, delete the file token.json.
SCOPES = ["https://www.googleapis.com/auth/presentations"]

def main():
    creds = None
    # The file token.json stores the user's access and refresh tokens, and is
    # created automatically when the authorization flow completes for the first
    # time.
    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)
    # If there are no (valid) credentials available, let the user log in.
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "credentials.json", SCOPES
            )
            creds = flow.run_local_server(port=0)
        # Save the credentials for the next run
        with open("token.json", "w") as token:
            token.write(creds.to_json())

    try:
        service = build("slides", "v1", credentials=creds)

        # Call the Slides API
        presentation = service.presentations().get(
            presentationId="YOUR_PRESENTATION_ID"
        ).execute()
        print(
            'Found presentation title: %s' % presentation.get("title")
        )
    except HttpError as error:
        print(f"An error occurred: {error}")
        print(error.content)

if __name__ == "__main__":
    main()

```

--------------------------------

### Main execution block (Python)

Source: https://developers.google.com/workspace/slides/api/quickstart/python

This is a standard Python construct to ensure that the main function of the script is called only when the script is executed directly, not when imported as a module.

```Python
if __name__ == "__main__":
  main()
```

--------------------------------

### Python Quickstart for Google Slides API

Source: https://developers.google.com/workspace/slides/api/quickstart/python_hl=zh-cn

This section details the steps to set up your environment, install the Google client library, and configure the Python code to interact with the Google Slides API.

```APIDOC
## Python Quickstart for Google Slides API

This guide will walk you through creating a Python command-line application that makes requests to the Google Slides API. It covers environment setup, library installation, and running a sample application.

### Prerequisites
* Python 3.10.7 or higher
* pip package manager
* A Google Cloud project
* A Google account

### Setup Environment
1.  **Enable the Google Slides API**:
    *   In the Google Cloud console, enable the Google Slides API.
    *   [Link to Enable API in Cloud Console](https://console.cloud.google.com/apis/library/slides.googleapis.com)

2.  **Configure OAuth Consent Screen**:
    *   If using a new Google Cloud project, configure the OAuth consent screen.
    *   Navigate to **Google Auth platform** > **Branding** in the Google Cloud console.
    *   Fill in the required fields: Application name, User support email.
    *   Select **Internal** for the user type.
    *   Provide a contact email for notifications.
    *   Agree to the Google API Services User Data Policy.

3.  **Create OAuth 2.0 Client ID**:
    *   Navigate to **Google Auth platform** > **Credentials** in the Google Cloud console.
    *   Click **Create Credentials** and select **Desktop app**.
    *   Enter a name for the credentials.
    *   Click **Create**.
    *   Save the downloaded JSON file as `credentials.json` in your working directory.

### Install Google Client Library
*   Install the Python Google client libraries:
    ```bash
    pip install --upgrade google-api-python-client google-auth-httplib2 google-auth-oauthlib
    ```

### Configure Example
1.  Create a file named `quickstart.py` in your working directory.
2.  Add the following Python code to `quickstart.py`:

    ```python
    import os.path

    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from googleapiclient.discovery import build
    from googleapiclient.errors import HttpError

    # If modifying these scopes, delete the file token.json.
    SCOPES = ["https://www.googleapis.com/auth/presentations.readonly"]

    # The ID of a sample presentation.
    PRESENTATION_ID = "1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc"


    def main():
      """Shows basic usage of the Slides API.
      Prints the number of slides and elements in a sample presentation.
      """
      creds = None
      # The file token.json stores the user's access and refresh tokens, and is
      # created automatically when the authorization flow completes for the first
      # time.
      if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)
      # If there are no (valid) credentials available, let the user log in.
      if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
          creds.refresh(Request())
        else:
          flow = InstalledAppFlow.from_client_secrets_file(
              "credentials.json", SCOPES
          )
          creds = flow.run_local_server(port=0)
        # Save the credentials for the next run
        with open("token.json", "w") as token:
          token.write(creds.to_json())

      try:
        service = build("slides", "v1", credentials=creds)

        # Call the Slides API
        presentation = (
            service.presentations().get(presentationId=PRESENTATION_ID).execute()
        )
        slides = presentation.get("slides")

        print(f"The presentation contains {len(slides)} slides:")
        for i, slide in enumerate(slides):
          print(
              f"- Slide #{i + 1} contains" 
              f" {len(slide.get('pageElements'))} elements."
          )
      except HttpError as err:
        print(err)


    if __name__ == "__main__":
      main()
    ```

### Run the Example
*   Execute the Python script from your terminal:
    ```bash
    python quickstart.py
    ```

### Next Steps
*   Explore other Google Slides API methods to manipulate presentations programmatically.
*   For production environments, familiarize yourself with authentication and authorization best practices.

```

--------------------------------

### Python Quickstart for Google Slides API

Source: https://developers.google.com/workspace/slides/api/quickstart/python

This snippet demonstrates how to set up and use the Google Slides API with Python. It covers authentication and basic operations for creating and manipulating presentations. Ensure you have the Google API client library for Python installed (`google-api-python-client`, `google-auth-httplib2`, `google-auth-oauthlib`).

```python
from __future__ import print_function

import pickle
import os.path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# If modifying these SCOPES, delete the file token.json.
SCOPES = ['https://www.googleapis.com/auth/presentations']

def main():
    """Shows basic usage of the Slides API.

    Creates a Presentation, then adds a slide and a text box.

    """
    creds = None
    # The file token.json stores the user's access and refresh tokens,
    # and is created automatically when the authorization flow completes
    # first time.
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)
    # If there are no (valid) credentials available, let the user log in.
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                'credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
        # Save the credentials for the next run
        with open('token.json', 'w') as token:
            token.write(creds.to_json())

    try:
        service = build('slides', 'v1', credentials=creds)

        # Call the Slides API
        create_presentation_request_body = {
            'title': 'New Presentation'
        }

        presentation = service.presentations().create(body=create_presentation_request_body)
        presentation = presentation.execute()  # Make the API call
        print('Created presentation with ID: %s' % presentation.get('presentationId'))
        return presentation.get('presentationId')

    except HttpError as error:
        print(error)
        return None

if __name__ == '__main__':
    main()

```

--------------------------------

### Python Quickstart for Google Slides API

Source: https://developers.google.com/workspace/slides/api/quickstart/python_hl=zh-tw

This section details the steps to set up your environment, install the client library, and configure and run a Python command-line application to interact with the Google Slides API.

```APIDOC
## Python Quickstart for Google Slides API

### Description
This guide will walk you through creating a Python command-line application that makes requests to the Google Slides API. It covers environment setup, client library installation, and running a sample application.

### Method
N/A (This is a setup and execution guide)

### Endpoint
N/A (This is a setup and execution guide)

### Parameters
N/A

### Request Example
N/A

### Response
N/A

## Steps:

### 1. Prerequisites
*   Python 3.10.7 or higher
*   pip package manager
*   A Google Cloud project
*   A Google account

### 2. Set up Environment
#### Enable the API
1.  Go to the Google Cloud console.
2.  Enable the Google Slides API.

#### Configure OAuth Consent Screen
1.  In the Google Cloud console, navigate to **Google Auth platform** > **Branding**.
2.  Configure the OAuth consent screen settings:
    *   **App name**: Enter your application name.
    *   **User support email**: Select a support email address.
    *   Click **Next**.
    *   Under **Target audience**, select **Internal**.
    *   Click **Next**.
    *   Under **Contact information**, enter an **email address** that can receive project change notifications.
    *   Click **Next**.
    *   In the **Completion** section, review the Google API Services User Data Policy and select **I agree to the Google API Services User Data Policy**.
    *   Click **Continue**.
    *   Click **Create**.

#### Authorize Credentials for Desktop Application
1.  Go to the Google Cloud console, navigate to **Google Auth platform** > **Credentials**.
2.  Click **Create Credentials**.
3.  Select **Application type** > **Desktop app**.
4.  In the **Name** field, enter a name for your credentials.
5.  Click **Create**.
6.  Save the downloaded JSON file as `credentials.json` and move it to your working directory.

### 3. Install Google Client Library
```bash
pip install --upgrade google-api-python-client google-auth-httplib2 google-auth-oauthlib
```

### 4. Set up the Sample
1.  In your working directory, create a file named `quickstart.py`.
2.  Add the following code to `quickstart.py`:

```python
import os.path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# If modifying these scopes, delete the file token.json.
SCOPES = ["https://www.googleapis.com/auth/presentations.readonly"]

# The ID of a sample presentation.
PRESENTATION_ID = "1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc"


def main():
  """Shows basic usage of the Slides API.
  Prints the number of slides and elements in a sample presentation.
  """
  creds = None
  # The file token.json stores the user's access and refresh tokens, and is
  # created automatically when the authorization flow completes for the first
  # time.
  if os.path.exists("token.json"):
    creds = Credentials.from_authorized_user_file("token.json", SCOPES)
  # If there are no (valid) credentials available, let the user log in.
  if not creds or not creds.valid:
    if creds and creds.expired and creds.refresh_token:
      creds.refresh(Request())
    else:
      flow = InstalledAppFlow.from_client_secrets_file(
          "credentials.json", SCOPES)
      creds = flow.run_local_server(port=0)
    # Save the credentials for the next run
    with open("token.json", "w") as token:
      token.write(creds.to_json())

  try:
    service = build("slides", "v1", credentials=creds)

    # Call the Slides API
    presentation = (
        service.presentations().get(presentationId=PRESENTATION_ID).execute()
    )
    slides = presentation.get("slides")

    print(f"The presentation contains {len(slides)} slides:")
    for i, slide in enumerate(slides):
      print(
          f"- Slide #{i + 1} contains"
          f" {len(slide.get('pageElements'))} elements."
      )
  except HttpError as err:
    print(err)


if __name__ == "__main__":
  main()
```

### 5. Run the Sample
Execute the following command in your terminal:

```bash
python quickstart.py
```

This will prompt you to authorize the application. After authorization, it will print the number of slides and elements in the sample presentation.

### 6. Next Steps
*   Explore other Google Slides API functionalities.
*   Learn more about authentication and authorization for production environments.
```

--------------------------------

### Python Quickstart for Google Slides API

Source: https://developers.google.com/workspace/slides/api/quickstart/python

This section details the steps to get started with the Google Slides API using Python. It covers setting up your environment and making your first API calls.

```APIDOC
## GET /v1/presentations

### Description
This endpoint retrieves a list of presentations.

### Method
GET

### Endpoint
/v1/presentations

### Parameters
#### Query Parameters
- **pageSize** (integer) - Optional - The maximum number of presentations to return.
- **pageToken** (string) - Optional - A page token, received from a previous `list` call.

### Request Example
```json
{
  "example": "No request body for GET"
}
```

### Response
#### Success Response (200)
- **presentations** (array) - A list of presentations.
  - **presentationId** (string) - The ID of the presentation.
  - **title** (string) - The title of the presentation.

#### Response Example
```json
{
  "presentations": [
    {
      "presentationId": "12345abcdef",
      "title": "My Presentation"
    }
  ]
}
```
```

--------------------------------

### Configure Quickstart Sample in Python

Source: https://developers.google.com/workspace/slides/api/quickstart/python

This Python code snippet is intended to be placed in a 'quickstart.py' file. It sets up the necessary configurations for the Google Slides API quickstart, likely involving authentication and API client initialization.

```python
import pickle
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

# If modifying these scopes, delete the file token.pickle.
SCOPES = ["https://www.googleapis.com/auth/documents.readonly"]
def main():
    creds = None
    # The file token.pickle stores the user's access and refresh tokens, and is
    # created automatically when the authorization flow completes for the first
    # time.
    if os.path.exists("token.pickle"):
        with open("token.pickle", "rb") as token:
            creds = pickle.load(token)
    # If there are no (valid) credentials available, let the user log in.
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "credentials.json", SCOPES)
            creds = flow.run_local_server(port=0)
        # Save the credentials for the next run
        with open("token.pickle", "wb") as token:
            pickle.dump(creds, token)

    service = build("slides", "v1", credentials=creds)

    # Call the Slides API
    result = service.presentations().get(presentationId='YOUR_PRESENTATION_ID').execute()
    print(f"We found the presentation with title: {result.get('title')}")

if __name__ == "__main__":
    main()

```

--------------------------------

### Iterate Through Slides and Count Elements (Python)

Source: https://developers.google.com/workspace/slides/api/quickstart/python

This snippet demonstrates how to iterate through slides in a presentation using the Google Slides API and Python. It prints the slide number and the count of page elements within each slide. It also includes basic error handling for HTTP requests.

```Python
for i, slide in enumerate(slides):
    print(
        f"- Slide #{i + 1} contains"
        f" {len(slide.get('pageElements'))} elements."
    )
except HttpError as err:
    print(err)
```

--------------------------------

### Python Quickstart for Google Slides API

Source: https://developers.google.com/workspace/slides/api/quickstart/python_hl=fa

This Python script demonstrates basic usage of the Google Slides API. It authenticates the user, fetches presentation details, and prints the number of slides and elements within a specified presentation. It requires 'credentials.json' for authentication and stores access tokens in 'token.json' for subsequent runs.

```python
import os.path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# If modifying these scopes, delete the file token.json.
SCOPES = ["https://www.googleapis.com/auth/presentations.readonly"]

# The ID of a sample presentation.
PRESENTATION_ID = "1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc"


def main():
  """Shows basic usage of the Slides API.
  Prints the number of slides and elements in a sample presentation.
  """
  creds = None
  # The file token.json stores the user's access and refresh tokens, and is
  # created automatically when the authorization flow completes for the first
  # time.
  if os.path.exists("token.json"):
    creds = Credentials.from_authorized_user_file("token.json", SCOPES)
  # If there are no (valid) credentials available, let the user log in.
  if not creds or not creds.valid:
    if creds and creds.expired and creds.refresh_token:
      creds.refresh(Request())
    else:
      flow = InstalledAppFlow.from_client_secrets_file(
          "credentials.json", SCOPES
      )
      creds = flow.run_local_server(port=0)
    # Save the credentials for the next run
    with open("token.json", "w") as token:
      token.write(creds.to_json())

  try:
    service = build("slides", "v1", credentials=creds)

    # Call the Slides API
    presentation = (
        service.presentations().get(presentationId=PRESENTATION_ID).execute()
    )
    slides = presentation.get("slides")

    print(f"The presentation contains {len(slides)} slides:")
    for i, slide in enumerate(slides):
      print(
          f"- Slide #{i + 1} contains"
          f" {len(slide.get('pageElements'))} elements."
      )
  except HttpError as err:
    print(err)


if __name__ == "__main__":
  main()

```

--------------------------------

### Run Python Quickstart Script

Source: https://developers.google.com/workspace/slides/api/quickstart/python_hl=fa

Executes the Python quickstart script 'quickstart.py' using the python3 interpreter. This command initiates the Google Slides API interaction after the script has been configured.

```bash
python3 quickstart.py
```

--------------------------------

### Python Client Library System Requirements

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=es-419

Details the system requirements for using the Python client library for the Google Slides API, including OS compatibility and Python version support.

```APIDOC
## Python Client Library System Requirements

### Description
View the system requirements for the Python client library, including supported operating systems and Python versions.

### Method
N/A (System Requirements)

### Endpoint
N/A

### Parameters
#### Operating Systems
- Linux
- macOS X
- Windows

#### Python Versions
- Version 1: Python 2.7 or later
- Version 2: Python 3.7 or later

### Request Example
N/A

### Response
N/A
```

--------------------------------

### Replace Text in Shape - Python

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=zh-cn

Replaces all text in a specified shape within a Google Slides presentation using Python. This function utilizes the Google API client library for Python to authenticate and interact with the Slides API. It includes placeholders for authentication setup.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def simple_text_replace(presentation_id, shape_id, replacement_text):
  """
  Run simple_text_replace the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """

```

--------------------------------

### Read Presentation Content using Google Slides API (Python)

Source: https://developers.google.com/workspace/slides/api/samples/reading

This snippet demonstrates how to read a Google Slides presentation's content using the Google Slides API in Python. It relies on the Google API Client Library for Python and proper authentication. The function returns the presentation's data.

```python
from googleapiclient.discovery import build

# Assume 'slides_service' is an authenticated Slides API service object
# For example:
# from google_auth_oauthlib.flow import InstalledAppFlow
# from google.auth.transport.requests import Request
# SCOPES = ['https://www.googleapis.com/auth/presentations.readonly']
# creds = ... # Load credentials
# slides_service = build('slides', 'v1', credentials=creds)

def read_presentation(slides_service, presentation_id):
    try:
        presentation = slides_service.presentations().get(presentationId=presentation_id).execute()
        print(f'Presentation title: {presentation.get("presentationId")}')
        # Process the presentation object as needed
        return presentation
    except Exception as e:
        print(f'An error occurred: {e}')
        return None

# Example usage:
# presentation_id = 'YOUR_PRESENTATION_ID'
# presentation_data = read_presentation(slides_service, presentation_id)

```

--------------------------------

### Authenticate and Get Presentation Slides - Python

Source: https://developers.google.com/workspace/slides/api/quickstart/python_hl=ko

This Python script demonstrates how to authenticate with the Google Slides API using OAuth 2.0, retrieve a presentation by its ID, and print the number of slides and elements within each slide. It handles credential storage and renewal.

```python
import os.path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# If modifying these SCOPES, delete the file token.json.
SCOPES = ["https://www.googleapis.com/auth/presentations.readonly"]

# The ID of a sample presentation.
PRESENTATION_ID = "1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc"


def main():
  """Shows basic usage of the Slides API.
  Prints the number of slides and elements in a sample presentation.
  """
  creds = None
  # The file token.json stores the user's access and refresh tokens, and is
  # created automatically when the authorization flow completes for the first
  # time.
  if os.path.exists("token.json"):
    creds = Credentials.from_authorized_user_file("token.json", SCOPES)
  # If there are no (valid) credentials available, let the user log in.
  if not creds or not creds.valid:
    if creds and creds.expired and creds.refresh_token:
      creds.refresh(Request())
    else:
      flow = InstalledAppFlow.from_client_secrets_file(
          "credentials.json", SCOPES
      )
      creds = flow.run_local_server(port=0)
    # Save the credentials for the next run
    with open("token.json", "w") as token:
      token.write(creds.to_json())

  try:
    service = build("slides", "v1", credentials=creds)

    # Call the Slides API
    presentation = (
        service.presentations().get(presentationId=PRESENTATION_ID).execute()
    )
    slides = presentation.get("slides")

    print(f"The presentation contains {len(slides)} slides:")
    for i, slide in enumerate(slides):
      print(
          f"- Slide #{i + 1} contains"
          f" {len(slide.get('pageElements'))} elements."
      )
  except HttpError as err:
    print(err)


if __name__ == "__main__":
  main()

```

--------------------------------

### Manually Install Google Slides API Python Client

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=de

This sequence of commands outlines the manual installation process for the Google Slides API client library for Python. It involves downloading the library, extracting the code, and running the setup script.

```bash
python setup.py install
```

--------------------------------

### Install Google Slides API Python Client (setuptools)

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=de

This command installs or upgrades the Google Slides API client library for Python using setuptools. This method can be used if pip is not your primary package manager, and may require sudo privileges.

```bash
easy_install --upgrade google-api-python-client
```

--------------------------------

### Create Presentation in Python

Source: https://developers.google.com/workspace/slides/api/guides/presentations

This Python function creates a Google Slides presentation. It uses google-auth and googleapiclient libraries for authentication and API interaction. The function requires pre-authorized user credentials and the Drive scope. It accepts a presentation title and returns the created presentation object.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def create_presentation(title):
  """
  Creates the Presentation the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """

```

--------------------------------

### Replace Text in Shape (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=zh-tw

Provides a Python function stub for replacing text in a shape within a Google Slides presentation. It outlines the necessary imports and function signature, indicating where the logic for authentication and API calls would be implemented.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def simple_text_replace(presentation_id, shape_id, replacement_text):
  """
  Run simple_text_replace the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  # Placeholder for actual implementation
  pass

```

--------------------------------

### Authenticate and Get Presentation Slides using Python

Source: https://developers.google.com/workspace/slides/api/quickstart/python_hl=bn

This Python code snippet shows how to authenticate with the Google Slides API using OAuth 2.0 credentials. It then retrieves a specified presentation and prints the number of slides and elements within each slide. Dependencies include google-api-python-client, google-auth-httplib2, and google-auth-oauthlib.

```python
import os.path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# If modifying these scopes, delete the file token.json.
SCOPES = ["https://www.googleapis.com/auth/presentations.readonly"]

# The ID of a sample presentation.
PRESENTATION_ID = "1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc"

def main():
  """Shows basic usage of the Slides API.
  Prints the number of slides and elements in a sample presentation.
  """
  creds = None
  # The file token.json stores the user's access and refresh tokens, and is
  # created automatically when the authorization flow completes for the first
  # time.
  if os.path.exists("token.json"):
    creds = Credentials.from_authorized_user_file("token.json", SCOPES)
  # If there are no (valid) credentials available, let the user log in.
  if not creds or not creds.valid:
    if creds and creds.expired and creds.refresh_token:
      creds.refresh(Request())
    else:
      flow = InstalledAppFlow.from_client_secrets_file(
          "credentials.json", SCOPES
      )
      creds = flow.run_local_server(port=0)
    # Save the credentials for the next run
    with open("token.json", "w") as token:
      token.write(creds.to_json())

  try:
    service = build("slides", "v1", credentials=creds)

    # Call the Slides API
    presentation = (
        service.presentations().get(presentationId=PRESENTATION_ID).execute()
    )
    slides = presentation.get("slides")

    print(f"The presentation contains {len(slides)} slides:")
    for i, slide in enumerate(slides):
      print(
          f"- Slide #{i + 1} contains"
          f" {len(slide.get('pageElements'))} elements."
      )
  except HttpError as err:
    print(err)


if __name__ == "__main__":
  main()

```

--------------------------------

### Python: Text Merging with Slides API and Google Sheets

Source: https://developers.google.com/workspace/slides/api/guides/merge

This Python function, `text_merging`, takes a template presentation ID and a data spreadsheet ID as input. It authenticates using default credentials, builds service objects for Slides, Sheets, and Drive APIs, fetches data from a specified range in the spreadsheet, and prepares for merging this data into the presentation. It requires the `google-api-python-client` library.

```python
from google.oauth2 import service_account
from googleapiclient.discovery import build

def text_merging(template_presentation_id, data_spreadsheet_id):
  """
  Run Text merging the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member

  try:
    service = build("slides", "v1", credentials=creds)
    sheets_service = build("sheets", "v4", credentials=creds)
    drive_service = build("drive", "v3", credentials=creds)
    # Use the Sheets API to load data, one record per row.
    data_range_notation = "Customers!A2:M6"
    sheets_response = (
        sheets_service.spreadsheets()
        .values()
        .get(spreadsheetId=data_spreadsheet_id, range=data_range_notation)
        .execute()
    )
    values = sheets_response.get("values")

    # For each record, create a new merged presentation.

```

--------------------------------

### Sunuyu Kopyala (Python)

Source: https://developers.google.com/workspace/slides/api/guides/presentations_hl=tr

Python kullanarak bir Google Slides sunusunu nasıl kopyalayacağınızı gösterir. Kimlik doğrulama için google.auth kullanılır ve Drive API v3 ile kopya oluşturulur. Giriş olarak sunu kimliği ve kopya başlığı alır, çıktı olarak kopya sununun kimliğini döndürür. HttpError hatalarını yakalar.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def copy_presentation(presentation_id, copy_title):
  """
  Kullanıcının erişebildiği Kopya Sunumunu oluşturur.
  Ortamdan önceden yetkilendirilmiş kullanıcı kimlik bilgilerini yükleyin.
  TODO(developer) - Uygulama için OAuth2'nin uygulama kılavuzlarına bakın
  https://developers.google.com/identity
  """

  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    drive_service = build("drive", "v3", credentials=creds)
    body = {"name": copy_title}
    drive_response = (
        drive_service.files().copy(fileId=presentation_id, body=body).execute()
    )
    presentation_copy_id = drive_response.get("id")

  except HttpError as error:
    print(f"Bir hata oluştu: {error}")
    print("Sunumlar kopyalanmadı")
    return error

  return presentation_copy_id
```

--------------------------------

### Create Google Slides Presentation using Python

Source: https://developers.google.com/workspace/slides/api/guides/presentations

This Python snippet demonstrates how to create a new Google Slides presentation. It requires the google-api-python-client library and authentication credentials. The function takes a presentation title as input and returns the created presentation object or an HttpError if an error occurs.

```python
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def create_presentation(title):
  creds, _ = google.auth.default()
  try:
    service = build("slides", "v1", credentials=creds)

    body = {"title": title}
    presentation = service.presentations().create(body=body).execute()
    print(
        f"Created presentation with ID: {(presentation.get('presentationId'))}"
    )
    return presentation

  except HttpError as error:
    print(f"An error occurred: {error}")
    print("presentation not created")
    return error


if __name__ == '__main__ == "__main__":
  # Put the title of the presentation

  create_presentation("finalp")
```

--------------------------------

### Initialize Google Slides API Client (Python)

Source: https://developers.google.com/workspace/slides/api/guides/merge

This Python code snippet shows the basic initialization of the Google Slides API client using the `google-api-python-client` library. It handles authentication and builds the service object, which is necessary for making any subsequent API calls. This is a foundational step for any Python-based Google Slides automation.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def main():
    # TODO(developer): Set up authentication and build the service.
    # Example: Using Application Default Credentials.
    creds, _ = google.auth.default()
    slides_service = build('slides', 'v1', credentials=creds)
    print('Slides service created successfully.')

if __name__ == '__main__':
    main()
```

--------------------------------

### Install Python Client Library (pip)

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=es-419

Instructions for installing the Google Slides API client library for Python using pip.

```APIDOC
## Install Python Client Library (pip)

### Description
Install the Google Slides API client library for Python using pip (preferred method). You may need to run `sudo` first.

### Method
Package Manager (pip)

### Endpoint
N/A

### Parameters
N/A

### Request Example
```bash
pip install --upgrade google-api-python-client
```

### Response
N/A
```

--------------------------------

### OAuth 2.0 Authentication Flow (Python)

Source: https://developers.google.com/workspace/slides/api/quickstart/python

This Python code manages the OAuth 2.0 authentication flow for Google Workspace APIs. It checks for existing credentials, refreshes them if they are expired and a refresh token is available, otherwise it initiates a local server flow to obtain new credentials. The obtained credentials are then saved to a token file.

```python
if creds and creds.expired and creds.refresh_token:
    creds.refresh(Request())
else:
    flow = InstalledAppFlow.from_client_secrets_file(
        "credentials.json", SCOPES
    )
    creds = flow.run_local_server(port=0)
# Save the credentials for the next run
with open("token.json", "w") as token:
    token.write(creds.to_json())
```

--------------------------------

### GET Request for presentations.get in Python

Source: https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations/get_hl=es-419

Ejemplo de cómo realizar una solicitud GET a la API de Google Slides para obtener una presentación específica usando Python. Requiere la biblioteca cliente de Google API y autenticación OAuth.

```python
from googleapiclient.discovery import build
from google.oauth2 import service_account

SCOPES = ['https://www.googleapis.com/auth/presentations.readonly']
SERVICE_ACCOUNT_FILE = 'path/to/your/credentials.json'

def get_presentation(presentation_id):
    """Obtiene una presentación de Google Slides."""
    credentials = service_account.Credentials.from_service_account_file(
        SERVICE_ACCOUNT_FILE, scopes=SCOPES)
    service = build('slides', 'v1', credentials=credentials)

    try:
        presentation = service.presentations().get(presentationId=presentation_id).execute()
        return presentation
    except Exception as e:
        print(f'An error occurred: {e}')
        return None

if __name__ == '__main__':
    presentation_id = 'YOUR_PRESENTATION_ID'  # Reemplazar con el ID de tu presentación
    presentation_data = get_presentation(presentation_id)
    if presentation_data:
        print('Presentation retrieved successfully:')
        # Aquí puedes procesar los datos de la presentación
        print(presentation_data)

```

--------------------------------

### Create Slide in Google Slides - Python

Source: https://developers.google.com/workspace/slides/api/guides/create-slide_hl=zh-tw

This Python snippet demonstrates how to create a new slide in a Google Slides presentation using the Google API client library for Python. It authenticates the user, builds the Slides API service, and sends a batch update request to create the slide.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def create_slide(presentation_id, page_id):
  """
  Creates the Presentation the user has access to.
  """
  creds, _ = google.auth.default(
      scopes=['https://www.googleapis.com/auth/presentations']
  )

  # Call the Slides API
  service = build('slides', 'v1', credentials=creds)

  requests = [
      {
          'createSlide': {
              'objectId': page_id,
              'insertionIndex': '0',
              'slideLayoutReference': {
                  'predefinedLayout': 'TITLE_ONLY'
              }
          }
      }
  ]

  body = {
      'requests': requests
  }
  try:
    response = service.presentations().batchUpdate(presentationId=presentation_id, body=body).execute()
    create_slide_response = response.get('replies')[0].get('createSlide')
    print(f"Created slide with ID: {create_slide_response.get('objectId')}")
    return response
  except HttpError as error:
    print(f"An error occurred: {error}")
    return error

```

--------------------------------

### Replace Text in Shape (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=he

Replaces all text in a shape with new text using the Google Slides API for Python. It uses google-auth to handle authentication and constructs batch update requests to delete existing text and insert new text.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def simple_text_replace(presentation_id, shape_id, replacement_text):
    """Replaces all text in a shape with new text.

    Args:
        presentation_id: The ID of the presentation.
        shape_id: The ID of the shape to update.
        replacement_text: The text to replace with.
    """
    # Disable OAuthlib's HTTPS verification when running locally.
    # *DO NOT* leave this option enabled in production.
    # os.environ["OAUTHLIB_INSECURE_TRANSPORT"] = "1"

    # TODO(developer) - Set to the path of the JSON key file for the service account.
    # The service account must have the Domain Admin delegate role.
    # To enable the API, go to https://console.cloud.google.com/apis/library/slides.googleapis.com
    # Consult https://cloud.google.com/docs/authentication/getting-started for more information.
    # credential, project = google.auth.default(scopes=["https://www.googleapis.com/auth/presentations"])

    try:
        service = build("slides", "v1", credentials=credential)

        # Construct the request to delete existing text and insert new text.
        requests = [
            {
                "deleteText": {
                    "objectId": shape_id,
                    "textRange": {
                        "type": "ALL",
                    },
                }
            },
            {
                "insertText": {
                    "objectId": shape_id,
                    "insertionIndex": 0,
                    "text": replacement_text,
                }
            },
        ]

        # Execute the batch update.
        body = {"requests": requests}
        response = (
            service.presentations()
            .batchUpdate(presentationId=presentation_id, body=body)
            .execute()
        )
        print(f"Replaced text in shape with ID: {shape_id}")
        return response

    except HttpError as error:
        print(f"An error occurred: {error}")
        return None


if __name__ == "__main__":
    # TODO(developer) Replace values below.
    presentation_id = "YOUR_PRESENTATION_ID"
    shape_id = "YOUR_SHAPE_ID"
    replacement_text = "YOUR_REPLACEMENT_TEXT"

    simple_text_replace(presentation_id, shape_id, replacement_text)

```

--------------------------------

### Initialize Google Slides API Client in Python

Source: https://developers.google.com/workspace/slides/api/guides/create-slide

This snippet shows the basic setup for using the Google Slides API with Python. It imports necessary libraries for authentication and building the service object. It's a foundational step before making any API requests.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
```

--------------------------------

### Create Presentation in Python

Source: https://developers.google.com/workspace/slides/api/guides/presentations_hl=he

This Python function creates a Google Slides presentation. It uses the `google-api-python-client` library and authenticates using default credentials. The function takes a title as input and prints the ID of the newly created presentation.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def create_presentation(title):
  """
  Creates the Presentation the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    service = build("slides", "v1", credentials=creds)

    body = {"title": title}
    presentation = service.presentations().create(body=body).execute()
    print(
        f"Created presentation with ID:{(presentation.get('presentationId'))}"
    )
    return presentation

  except HttpError as error:
    print(f"An error occurred: {error}")
    print("presentation not created")
    return error


if __name__ == "__main__":
  # Put the title of the presentation

  create_presentation("finalp")
```

--------------------------------

### Python Client Library

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=es-419

Information on getting started with the Google Slides API using the Google API Client Library for Python (v1/v2), with links to PyDoc and the developer's guide.

```APIDOC
## Python Client Library

### Description
Get started with the Google Slides API using the Google API Client Library for Python (v1/v2). Explore the PyDoc reference and the client library developer's guide for more details.

### Method
N/A (Library installation)

### Endpoint
N/A

### Parameters
N/A

### Request Example
N/A

### Response
N/A
```

--------------------------------

### Install Python Client Library (Manual)

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=es-419

Instructions for manually downloading and installing the Google Slides API client library for Python.

```APIDOC
## Install Python Client Library (Manual)

### Description
Manually download and install the Google Slides API client library for Python.

### Method
Manual Installation

### Endpoint
N/A

### Parameters
N/A

### Request Example
1. Download the latest client library for Python.
2. Unzip the code.
3. Install: `python setup.py install`

### Response
N/A
```

--------------------------------

### Install Google Client Library for Python

Source: https://developers.google.com/workspace/slides/api/quickstart/python_hl=tr

This command installs the necessary Google client libraries for Python to interact with Google APIs, including the Slides API. It ensures you have the latest versions of the API client, httplib2, and oauthlib.

```bash
pip install --upgrade google-api-python-client google-auth-httplib2 google-auth-oauthlib

```

--------------------------------

### Replace Text in Shape using Google Slides API (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=pt-br

This Python snippet demonstrates how to replace existing text within a specified shape in a Google Slides presentation. It utilizes the Google API client library for Python and requires pre-authorized credentials. The function takes the presentation ID, shape ID, and the new replacement text as input.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def simple_text_replace(presentation_id, shape_id, replacement_text):
  """
  Run simple_text_replace the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    slides_service = build("slides", "v1", credentials=creds)
    # Remove existing text in the shape, then insert new text.
    requests = []
    requests.append(
        {"deleteText": {"objectId": shape_id, "textRange": {"type": "ALL"}}}
    )
    requests.append(
        {
            "insertText": {
                "objectId": shape_id,
                "insertionIndex": 0,
                "text": replacement_text,
            }
        }
    )

    # Execute the requests.
    body = {"requests": requests}
    response = (
        slides_service.presentations()
        .batchUpdate(presentationId=presentation_id, body=body)
        .execute()
    )
    print(f"Replaced text in shape with ID: {shape_id}")
    return response
  except HttpError as error:
    print(f"An error occurred: {error}")
    print("Text is not merged")
    return error


if __name__ == "__main__":
  # Put the presentation_id, shape_id and replacement_text
  simple_text_replace(
      "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4",
      "MyTextBox_6",
      "GWSpace_now",
  )
```

--------------------------------

### Refresh Sheets Chart in Google Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/add-chart_hl=ru

This Python function refreshes a Google Sheets chart within a Google Slides presentation. It takes the presentation ID and the chart's object ID as input. The code utilizes the Google API Client for Python to authenticate and communicate with the Slides API, ensuring the chart reflects the most current data from its associated Google Sheet.

```Python
from __future__ import annotations

import google.auth

from google.api_core.exceptions import GoogleAPIError
from google.api_core.retry import Retry
from google.oauth2 import service_account
from google.protobuf import json_format
from google.protobuf.struct_pb2 import Value


def refresh_sheets_chart(presentation_id: str, presentation_chart_id: str) -> dict:
    """Refresh a linked Sheets chart.

    Args:
        presentation_id:
            The ID of the presentation to update.
        presentation_chart_id:
            The ID of the chart to refresh.

    Returns:
        An dictionary containing the results of the update.

    Raises:
        GoogleAPIError:
            If the API call fails.
    """
    try:
        # Use Application Default Credentials to get authentication.
        # See:
        # https://developers.google.com/identity/protocols/application-default-credentials
        creds, project = google.auth.default(scopes=["https://www.googleapis.com/auth/presentations"])

        # Build the service object.
        service = google.auth.transport.requests.Request()
        creds.refresh(service)
        slides_service = build("slides", "v1", credentials=creds)

        # Define the update request body.
        requests = {
            "requests": [
                {
                    "refreshSheetsChart": {
                        "objectId": presentation_chart_id
                    }
                }
            ]
        }

        # Execute the request.
        response = (
            slides_service.presentations()
            .batchUpdate(presentationId=presentation_id, body=requests)
            .execute()
        )

        return response

    except GoogleAPIError as error:
        print(f"An API error occurred: {error}")
        raise


# Example usage:
# refresh_sheets_chart("YOUR_PRESENTATION_ID", "YOUR_CHART_ID")

```

--------------------------------

### Replace Text in Shape - Python

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=ko

This Python snippet demonstrates how to replace existing text within a specified shape in a Google Slides presentation. It utilizes the Google API client library for Python and requires authentication credentials. The function takes presentation ID, shape ID, and the replacement text as input, and handles potential HTTP errors.

```python
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def simple_text_replace(presentation_id, shape_id, replacement_text):
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    slides_service = build("slides", "v1", credentials=creds)
    # Remove existing text in the shape, then insert new text.
    requests = []
    requests.append(
        {"deleteText": {"objectId": shape_id, "textRange": {"type": "ALL"}}}
    )
    requests.append(
        {
            "insertText": {
                "objectId": shape_id,
                "insertionIndex": 0,
                "text": replacement_text,
            }
        }
    )

    # Execute the requests.
    body = {"requests": requests}
    response = (
        slides_service.presentations()
        .batchUpdate(presentationId=presentation_id, body=body)
        .execute()
    )
    print(f"Replaced text in shape with ID: {shape_id}")
    return response
  except HttpError as error:
    print(f"An error occurred: {error}")
    print("Text is not merged")
    return error


if __name__ == "__main__":
  # Put the presentation_id, shape_id and replacement_text
  simple_text_replace(
      "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4",
      "MyTextBox_6",
      "GWSpace_now",
  )

```

--------------------------------

### Exemplo de Snippet de Código para Suporte Técnico (Python)

Source: https://developers.google.com/workspace/slides/api/support_hl=pt-br

Ao entrar em contato com o suporte do Google Workspace para problemas com a API do Google Slides, forneça um pequeno snippet de código de amostra para reproduzir o problema. Este exemplo demonstra uma estrutura básica em Python.

```python
def reproduce_issue(service):
    # Adicione aqui o código que reproduz o problema
    # Exemplo: Criar uma nova apresentação
    presentation = {
        'title': 'Problema de Exemplo'
    }
    try:
        new_presentation = service.presentations().create(body=presentation).execute()
        print(f"Nova apresentação criada: {new_presentation.get('presentationId')}")
    except Exception as e:
        print(f"Erro ao criar apresentação: {e}")

# Supondo que 'service' seja um objeto de serviço autenticado da API do Google Slides
```

--------------------------------

### Google Sheets'ten Slayta Grafik Ekleme (Python)

Source: https://developers.google.com/workspace/slides/api/guides/add-chart_hl=tr

Bu örnek, Google Sheets'te oluşturulan bir grafiği Google Slides sunusuna eklemek için Python'da Google Slides API'sini kullanır. Grafiğin statik bir resim olarak mı yoksa gelecekte yenilenebilecek bir nesne olarak mı ekleneceğini belirten LinkingMode parametresini içerir. Bu işlevsellik için Google Sheets API'sine erişim gereklidir.

```python
from google.protobuf import json_format
from google.protobuf.struct_pb2 import Value
from googleapiclient.discovery import build

SCOPES = [
    "https://www.googleapis.com/auth/presentations",
    "https://www.googleapis.com/auth/drive.file",
]


def main():
    service = build("slides", "v1", credentials=creds)
    slide_id = "your-slide-id"
    spreadsheet_id = "your-spreadsheet-id"
    chart_id = "your-chart-id"

    # Örnek: Statik bir resim olarak grafik ekleme
    chart_response_static = (
        service.presentations()
        .batchUpdate(
            presentationId=presentation_id,
            body={
                "requests": [
                    {
                        "createSheetsChart": {
                            "objectId": "my_new_chart_static",
                            "spreadsheetId": spreadsheet_id,
                            "chartId": chart_id,
                            "linkingMode": "NOT_LINKED_IMAGE",
                            "pageObjectId": slide_id,
                            "transform": {
                                "scaleX": 1.0,
                                "scaleY": 1.0,
                                "translateX": 100000,
                                "translateY": 100000,
                            },
                        }
                    }
                ]
            },
        )
        .execute()
    )

    # Örnek: Bağlantılı bir nesne olarak grafik ekleme
    chart_response_linked = (
        service.presentations()
        .batchUpdate(
            presentationId=presentation_id,
            body={
                "requests": [
                    {
                        "createSheetsChart": {
                            "objectId": "my_new_chart_linked",
                            "spreadsheetId": spreadsheet_id,
                            "chartId": chart_id,
                            "linkingMode": "LINKED",
                            "pageObjectId": slide_id,
                            "transform": {
                                "scaleX": 1.0,
                                "scaleY": 1.0,
                                "translateX": 100000,
                                "translateY": 100000,
                            },
                        }
                    }
                ]
            },
        )
        .execute()
    )

    print(chart_response_static)
    print(chart_response_linked)

if __name__ == "__main__":
    main()

```

--------------------------------

### Create Presentation in Python

Source: https://developers.google.com/workspace/slides/api/guides/presentations_hl=ar

Creates a Google Slides presentation with a specified title using the Google Slides API for Python. It loads pre-authorized credentials from the environment and builds the Slides service. The presentation ID is printed, and HTTP errors are handled.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def create_presentation(title):
  """
  Creates the Presentation the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    service = build("slides", "v1", credentials=creds)

    body = {"title": title}
    presentation = service.presentations().create(body=body).execute()
    print(
        f"Created presentation with ID:{(presentation.get('presentationId'))}"
    )
    return presentation

  except HttpError as error:
    print(f"An error occurred: {error}")
    print("presentation not created")
    return error


if __name__ == "__main__":
  # Put the title of the presentation

  create_presentation("finalp")
```

--------------------------------

### Update Text Style in Google Slides API (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=fa

This Python snippet demonstrates how to update the text style for a specific shape in a Google Slides presentation using the Slides API. It includes handling HTTP errors and executing batch updates.

```python
def text_style_update(presentation_id, shape_id):
    {
        "requests": requests
    }
    response = (
        service.presentations()
        .batchUpdate(presentationId=presentation_id, body=body)
        .execute()
    )
    print(f"Updated the text style for shape with ID:{shape_id}")

    return response
  except HttpError as error:
    print(f"An error occurred: {error}")
    return error


if __name__ == "__main__":
  # Put the presentation_id, shape_id of slides
  # to be submitted.
  text_style_update(
      "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4", "MyTextBox_9"
  )
```
```

--------------------------------

### Authenticate and Read Presentation Details - Python

Source: https://developers.google.com/workspace/slides/api/quickstart/python

This Python script authenticates with the Google Slides API using OAuth 2.0, enabling read-only access to presentations. It requires the `google-auth-oauthlib` and `google-api-python-client` libraries. The script handles token storage and retrieval, and upon successful authentication, it can be used to fetch details like the number of slides and elements within a specified presentation ID.

```python
import os.path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# If modifying these scopes, delete the file token.json.
SCOPES = ["https://www.googleapis.com/auth/presentations.readonly"]

# The ID of a sample presentation.
PRESENTATION_ID = "1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc"

def main():
  """Shows basic usage of the Slides API.
  Prints the number of slides and elements in a sample presentation.
  """
  creds = None
  # The file token.json stores the user's access and refresh tokens, and is
  # created automatically when the authorization flow completes for the first
  # time.
  if os.path.exists("token.json"):
    creds = Credentials.from_authorized_user_file("token.json", SCOPES)
  # If there are no (valid) credentials available, let the user log in.
  if not creds or not creds.valid:

```

--------------------------------

### Python Client Library Installation

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=bn

Detailed steps for installing the Google Slides API client library for Python using pip or setup tools, including requirements and App Engine considerations.

```APIDOC
## Python Client Library Installation (v1/v2)

### Description
This page provides information on getting started with the Google Slides API using the Google API Client Library for Python (v1/v2). It covers system requirements and installation methods, including managed and manual installation, with specific guidance for App Engine.

### System Requirements
*   **Operating Systems:** Linux, macOS X, Windows
*   **Python Version:** Python 2.7 or higher for v1 client library; Python 3.7 or higher for v2 client library.

### Managed Install
Use `pip` or `setup tools` to manage your installation. You might need to run these commands with `sudo`.

*   **pip (Recommended):**
    ```bash
    pip install --upgrade google-api-python-client
    ```

*   **setup tools:**
    ```bash
    easy_install --upgrade google-api-python-client
    ```

### Manual Install
1.  Download the latest client library for Python [here](link-to-python-library-download).
2.  Unpack the code.
3.  Install:
    ```bash
    python setup.py install
    ```

### App Engine
Since the Python client libraries are not pre-installed in the App Engine Python runtime environment, you must copy them into your application as third-party libraries.

### Further Information
* [Browse PyDoc reference for the Google Slides API.](link-to-pydoc)
* [Read the developer's guide for the Google API Client Library for Python (v1/v2).](link-to-python-guide)
```

--------------------------------

### Update Text Style in Google Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=ar

This Python snippet shows how to update text styles in a Google Slides presentation using the Google API Client Library for Python. It defines a function that takes presentation and shape IDs as input and constructs a list of requests to modify text properties like boldness, font attributes, color, and hyperlinks.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def text_style_update(presentation_id, shape_id):
  """
  create_sheets_chart the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    service = build("slides", "v1", credentials=creds)
    # Update the text style so that the first 5 characters are bolded
    # and italicized, the next 5 are displayed in blue 14 pt Times
    # New Roman font, and the next 5 are hyperlinked.
    requests = [
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 0,
                    "endIndex": 5,
                },
                "style": {"bold": True, "italic": True},
                "fields": "bold,italic",
            }
        },
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 5,
                    "endIndex": 10,
                },
                "style": {
                    "fontFamily": "Times New Roman",
                    "fontSize": {"magnitude": 14, "unit": "PT"},
                    "foregroundColor": {
                        "opaqueColor": {
                            "rgbColor": {
                                "blue": 1.0,
                                "green": 0.0,
                                "red": 0.0,
                            }
                        }
                    },
                },
                "fields": "foregroundColor,fontFamily,fontSize",
            }
        },
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 10,
                    "endIndex": 15,
                },
                "style": {"link": {"url": "www.example.com"}},
                "fields": "link",
            }
        },
    ]

    # Execute the requests.
    body = {"requests": requests}
    response = (
        service.presentations()
        .batchUpdate(presentationId=presentation_id, body=body)
        .execute()
    )
    print(f"Updated the text style for shape with ID:{shape_id}")

    return response

```

--------------------------------

### Create Slide in Google Slides API (Python)

Source: https://developers.google.com/workspace/slides/api/guides/create-slide_hl=bn

Demonstrates creating a slide in a Google Slides presentation using Python and the Google API client library. It loads credentials from the environment and executes a batch update request to add a slide with a predefined layout.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def create_slide(presentation_id, page_id):
  """
  Creates the Presentation the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.\n  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    service = build("slides", "v1", credentials=creds)
    # Add a slide at index 1 using the predefined
    # 'TITLE_AND_TWO_COLUMNS' layout and the ID page_id.
    requests = [
        {
            "createSlide": {
                "objectId": page_id,
                "insertionIndex": "1",
                "slideLayoutReference": {
                    "predefinedLayout": "TITLE_AND_TWO_COLUMNS"
                },
            }
        }
    ]

    # If you wish to populate the slide with elements,
    # add element create requests here, using the page_id.

    # Execute the request.
    body = {"requests": requests}
    response = (
        service.presentations()
        .batchUpdate(presentationId=presentation_id, body=body)
        .execute()
    )
    create_slide_response = response.get("replies")[0].get("createSlide")
    print(f"Created slide with ID:{(create_slide_response.get('objectId'))}")
  except HttpError as error:
    print(f"An error occurred: {error}")
    print("Slides not created")
    return error

  return response


if __name__ == "__main__":
  # Put the presentation_id, Page_id of slides whose list needs
  # to be submitted.
  create_slide("12SQU9Ik-ShXecJoMtT-LlNwEPiFR7AadnxV2KiBXCnE", "My4ndpage")
```

--------------------------------

### Handle HTTP Errors in Python

Source: https://developers.google.com/workspace/slides/api/guides/add-chart

This Python snippet demonstrates how to catch and handle HttpError exceptions that may occur during API requests. It prints an error message and returns the error object. This is crucial for robust API interaction.

```python
except HttpError as error:
    print(f"An error occurred: {error}")
    return error
```

--------------------------------

### Python Client Library Setup

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=es

Guidance on installing and using the Google Slides API client library for Python (v1/v2), including system requirements and installation methods.

```APIDOC
## Python Client Library

### Description
This page contains information on how to get started using the Google Slides API with the Google API Client Library for Python (v1/v2). For more information, consult the following documentation:

### System Requirements
- Operating Systems: Linux, macOS X, Windows
- Python 2.7 or later for v1 client library.
- Python 3.7 or later for v2 client library.

### Installation

You can use a package manager or download and install the Python client library manually.

#### Managed Installation
Use pip or setuptools for managed installation (you may need to run `sudo` first).

**pip (preferred option):**
```bash
pip install --upgrade google-api-python-client
```

**setuptools:**
```bash
easy_install --upgrade google-api-python-client
```

#### Manual Installation
1. Download the latest client library for Python.
2. Unzip the code.
3. Install:
   ```bash
   python setup.py install
   ```

### App Engine
Since Python client libraries are not installed in the App Engine runtime for Python, you must copy them into your application, similar to third-party libraries.

### Further Reading
- Explore the PyDoc reference for the Google Slides API.
- Read the Google API Client Library for Python (v1/v2) developer's guide.
```

--------------------------------

### Copy Presentation using Python

Source: https://developers.google.com/workspace/slides/api/guides/presentations

This Python function copies an existing Google Slides presentation. It authenticates using default credentials, builds a Drive API service client, and then requests a copy of the presentation with a new title. The function requires the original presentation's ID and the desired title for the copy. Error handling for HTTP requests is included.

```Python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def copy_presentation(presentation_id, copy_title):
  """
  Creates the copy Presentation the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """

  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    drive_service = build("drive", "v3", credentials=creds)
    body = {"name": copy_title}
    drive_response = (

```

--------------------------------

### Create and Embed Google Sheets Chart in Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/add-chart

This Python example demonstrates how to add a chart from Google Sheets to a Google Slides presentation. It utilizes the Google Slides API's batchUpdate method with CreateSheetsChartRequest. Ensure you have the necessary credentials and have installed the Google Client Library for Python.

```python
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

# --- Authentication and Setup ---
# Replace with your actual credentials and token information
SCOPES = ['https://www.googleapis.com/auth/presentations', 'https://www.googleapis.com/auth/spreadsheets.readonly']
CREDENTIALS_FILE = 'credentials.json'
TOKEN_FILE = 'token.json'

creds = None
try:
    creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)
except FileNotFoundError:
    # Handle token generation flow if token.json doesn't exist
    pass

# Build the Slides API service
sides_service = build('slides', 'v1', credentials=creds)

# --- Chart and Presentation Details ---
PRESENTATION_ID = 'YOUR_PRESENTATION_ID'
SHEET_ID = 'YOUR_SHEET_ID'
CHART_ID = 'YOUR_CHART_ID' # This is the ID of the chart within the Google Sheet
SLIDE_ID = 'YOUR_SLIDE_ID' # Optional: Specify a slide ID to add the chart to, otherwise it adds to the first slide

# --- Define the request to add the chart ---
requests = [
    {
        'createSheetsChart': {
            'presentationId': PRESENTATION_ID,
            'chartId': CHART_ID,
            'spreadsheetId': SHEET_ID,
            'linkingMode': 'LINKED', # or 'NOT_LINKED_IMAGE'
            'objectId': 'my_chart_object_id', # Unique ID for the chart on the slide
            'cellLocation': {
                'objectId': SLIDE_ID if SLIDE_ID else 'YOUR_FIRST_SLIDE_OBJECT_ID', # Specify a slide
                'rowIndex': 5, # Row to place the top-left corner of the chart
                'columnIndex': 3 # Column to place the top-left corner of the chart
            }
        }
    }
]

# Execute the batch update
body = {
    'requests': requests
}

response = sides_service.presentations().batchUpdate(
    presentationId=PRESENTATION_ID, body=body).execute()

print(f'Chart added to presentation: {response}')

```

--------------------------------

### Python Client Library

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=zh-cn

Instructions for using the Python client library (v1/v2) for the Google Slides API, including system requirements and installation methods.

```APIDOC
## Python Client Library

### Description
This page covers how to get started with the Google Slides API using the Python client library (v1/v2). For more details, refer to the following documentation:

* Browse the PyDoc reference documentation for the Google Slides API.
* Read the developer's guide for the Python client library (v1/v2) for Google APIs.

### System Requirements
* Operating System: Linux, macOS X, Windows
* Python: v1 client requires Python 2.7+; v2 client requires Python 3.7+.

### Installation
**Hosted Installation (Recommended):**
Using pip:
```bash
pip install --upgrade google-api-python-client
```
Using Setuptools:
```bash
easy_install --upgrade google-api-python-client
```

**Manual Installation:**
1. Download the latest Python client library.
2. Unzip the code.
3. Install:
   ```bash
   python setup.py install
   ```

### App Engine
Copy the client libraries into your application as you would with any third-party library, as they are not pre-installed in the App Engine Python runtime environment.
```

--------------------------------

### Move Slides to New Position - Python

Source: https://developers.google.com/workspace/slides/api/samples/slides

This Python code sample demonstrates how to move slides to a new position in a Google Slides presentation using the `batchUpdate` method and `UpdateSlidesPositionRequest`. It requires slide IDs and an insertion index.

```python
# Assumes 'presentation_id' and slide IDs ('PAGE_ID', 'PAGE_ID2') are defined.
# Assumes 'service' is an authenticated Google Slides API service object.

requests = [
    {
        'updateSlidesPosition': {
            'slideObjectIds': ['PAGE_ID', 'PAGE_ID2'],
            'insertionIndex': 0
        }
    }
]

body = {
    'requests': requests
}

result = service.presentations().batchUpdate(
    presentationId=presentation_id, body=body).execute()
```

--------------------------------

### Install Python Client Library (setuptools)

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=es-419

Instructions for installing the Google Slides API client library for Python using setuptools.

```APIDOC
## Install Python Client Library (setuptools)

### Description
Install the Google Slides API client library for Python using setuptools.

### Method
Package Manager (setuptools)

### Endpoint
N/A

### Parameters
N/A

### Request Example
```bash
easy_install --upgrade google-api-python-client
```

### Response
N/A
```

--------------------------------

### Python Client Library Installation

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=zh-tw

Instructions for installing the Google API client library for Python (v1/v2), including system requirements and installation methods.

```APIDOC
## Python Client Library

### Description

This page provides information on getting started with the Google Slides API using the Google API client library for Python (v1/v2). Check the PyDoc reference and developer guide for more details.

### System Requirements

- **Operating Systems:** Linux, macOS X, Windows
- **Python Version:** v1 requires Python 2.7+, v2 requires Python 3.7+

### Installing the Client Library

**Using a Package Manager (Recommended)**

Using `pip`:

```bash
pip install --upgrade google-api-python-client
```

Using `setuptools`:

```bash
easy_install --upgrade google-api-python-client
```

**Manual Installation**

1. Download the latest Python client library.
2. Uncompress the code.
3. Install using:
   ```bash
   python setup.py install
   ```

**App Engine**

For App Engine Python runtimes, copy the client library into your application directory as a third-party library.

### Further Reading

- [Google Slides API PyDoc Reference](link_to_pydoc)
- [Google API Client Library for Python v1/v2 Developer's Guide](link_to_python_guide)
```

--------------------------------

### App Engine Considerations for Python Client Library

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=es-419

Guidance on integrating the Python client library into an App Engine application, as it's not pre-installed in the runtime.

```APIDOC
## App Engine Considerations for Python Client Library

### Description
Since Python client libraries are not pre-installed in the App Engine runtime, you need to copy them into your application, similar to other third-party libraries.

### Method
N/A (App Engine Integration)

### Endpoint
N/A

### Parameters
N/A

### Request Example
N/A

### Response
N/A
```

--------------------------------

### Replace Text in Shape (Python) - Google Slides API

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=ko

Replaces existing text in a shape with new text using the Google Slides API in Python. This snippet shows how to authenticate, build the Slides API service, define deletion and insertion requests, and execute a batch update.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def simple_text_replace(presentation_id, shape_id, replacement_text):
  """
  Run simple_text_replace the user has access to.
  Load pre-authorized user credentials from the environment.
  """
  creds, _ = google.auth.default(
      scopes=["https://www.googleapis.com/auth/presentations"]
  )
  # Call the Slides API
  service = build("slides", "v1", credentials=creds)

  requests = [
      {
          "deleteText": {
              "objectId": shape_id,
              "textRange": {
                  "type": "ALL",
              }
          }
      },
      {
          "insertText": {
              "objectId": shape_id,
              "insertionIndex": 0,
              "text": replacement_text,
          }
      },
  ]

  try:
    response = service.presentations()
    .batchUpdate(presentationId=presentation_id, body={"requests": requests})
    .execute()
    print(f"Replaced text in shape with ID: {shape_id}")
    return response
  except HttpError as error:
    print(f"An API error occurred: {error}")
    return error
```

--------------------------------

### Create Textbox with Text in Python

Source: https://developers.google.com/workspace/slides/api/guides/add-shape_hl=ko

This Python snippet demonstrates how to create a textbox and insert text into it using the Google Slides API. It handles potential HTTP errors during the API call.

```python
from googleapiclient.errors import HttpError

def create_textbox_with_text(presentation_id, page_id):
    # Placeholder for requests definition
    requests = [] 
    body = {"requests": requests}
    try:
        response = (
            service.presentations()
            .batchUpdate(presentationId=presentation_id, body=body)
            .execute()
        )
        create_shape_response = response.get("replies")[0].get("createShape")
        print(f"Created textbox with ID:{(create_shape_response.get('objectId'))}")
    except HttpError as error:
        print(f"An error occurred: {error}")
        return error
    return response

if __name__ == "__main__":
  # Put the presentation_id, Page_id of slides whose list needs
  # to be submitted.
  create_textbox_with_text(
      "12SQU9Ik-ShXecJoMtT-LlNwEPiFR7AadnxV2KiBXCnE", "Myfirstpage"
  )

```

--------------------------------

### Python: Merge Text in Google Slides Presentation

Source: https://developers.google.com/workspace/slides/api/guides/merge

This Python snippet demonstrates how to merge text data into a Google Slides presentation. It uses the Google API client library to interact with the Slides API. The function takes a template presentation ID and a data spreadsheet ID as input. It handles potential HTTP errors during the API call.

```python
def text_merging(
    template_presentation_id: str,
    data_spreadsheet_id: str
) -> None:
    try:
        slides_service = build("slides", "v1", credentials=get_credentials())

        # Call the Slides API to duplicate the presentation.
        duplicate_request = {
            "name": "Duplicated Presentation"
        }
        response = (
            slides_service.presentations()
            .batchUpdate(presentationId=template_presentation_id, body=duplicate_request)
            .execute()
        )
        presentation_copy_id = response.get("presentationId")

        # Call the Sheets API to get the data.
        sheets_service = build("sheets", "v4", credentials=get_credentials())

        # Call the Slides API to replace text.
        requests = []
        response = (
            sheets_service.spreadsheets()
            .values()
            .get(spreadsheetId=data_spreadsheet_id, range=data_range_notation)
            .execute()
        )
        values = response.get("values", [])

        if not values:
            print("No data found.")
            return

        for row in values:
            requests.append({
                "replaceAllText": {
                    "containsText": {"text": row[0]},
                    "replaceText": row[1],
                }
            })

        slides_response = (
            slides_service.presentations()
            .batchUpdate(presentationId=presentation_copy_id, body={"requests": requests})
            .execute()
        )
        num_replacements = len(requests)

        customer_name = values[0][0]  # Assuming customer name is in the first column
        print(
            f"Created presentation for {customer_name} with ID: {presentation_copy_id}"
        )
        print(f"Replaced {num_replacements} text instances")

    except HttpError as error:
        print(f"An error occurred: {error}")
        return error


if __name__ == "__main__":
  # Put the template_presentation_id, data_spreadsheet_id
  # of slides

  text_merging(
      "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4",
      "17eqFZl_WK4WVixX8PjvjfLD77DraoFwMDXeiHB3dvuM",
  )
```

--------------------------------

### Merge Text into Slides Presentation (Python)

Source: https://developers.google.com/workspace/slides/api/guides/merge_hl=zh-tw

This Python snippet automates text merging into Google Slides presentations. It fetches data from a Google Sheet, duplicates a template presentation using the Drive API, and then updates the duplicated presentation by replacing placeholder text with the fetched data. Error handling for API requests is included.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def text_merging(template_presentation_id, data_spreadsheet_id):
  """
  Run Text merging the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member

  try:
    service = build("slides", "v1", credentials=creds)
    sheets_service = build("sheets", "v4", credentials=creds)
    drive_service = build("drive", "v3", credentials=creds)
    # Use the Sheets API to load data, one record per row.
    data_range_notation = "Customers!A2:M6"
    sheets_response = (
        sheets_service.spreadsheets()
        .values()
        .get(spreadsheetId=data_spreadsheet_id, range=data_range_notation)
        .execute()
    )
    values = sheets_response.get("values")

    # For each record, create a new merged presentation.
    for row in values:
      customer_name = row[2]  # name in column 3
      case_description = row[5]  # case description in column 6
      total_portfolio = row[11]  # total portfolio in column 12

      # Duplicate the template presentation using the Drive API.
      copy_title = customer_name + " presentation"
      body = {"name": copy_title}
      drive_response = (
          drive_service.files()
          .copy(fileId=template_presentation_id, body=body)
          .execute()
      )
      presentation_copy_id = drive_response.get("id")

      # Create the text merge (replaceAllText) requests
      # for this presentation.
      requests = [
          {
              "replaceAllText": {
                  "containsText": {
                      "text": "{{customer-name}}",
                      "matchCase": True,
                  },
                  "replaceText": customer_name,
              }
          },
          {
              "replaceAllText": {
                  "containsText": {
                      "text": "{{case-description}}",
                      "matchCase": True,
                  },
                  "replaceText": case_description,
              }
          },
          {
              "replaceAllText": {
                  "containsText": {
                      "text": "{{total-portfolio}}",
                      "matchCase": True,
                  },
                  "replaceText": total_portfolio,
              }
          },
      ]

      # Execute the requests for this presentation.
      body = {"requests": requests}
      response = (
          service.presentations()
          .batchUpdate(presentationId=presentation_copy_id, body=body)
          .execute()
      )

      # Count the total number of replacements made.
      num_replacements = 0
      for reply in response.get("replies"):
        if reply.get("occurrencesChanged") is not None:
          num_replacements += reply.get("replaceAllText").get(
              "occurrencesChanged"
          )
      print(
          "Created presentation for "
          f"{customer_name} with ID: {presentation_copy_id}"
      )
      print(f"Replaced {num_replacements} text instances")

  except HttpError as error:
    print(f"An error occurred: {error}")
    return error


if __name__ == "__main__":
  # Put the template_presentation_id, data_spreadsheet_id
  # of slides

  text_merging(
      "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4",
      "17eqFZl_WK4WVixX8PjvjfLD77DraoFwMDXeiHB3dvuM",
  )

```

--------------------------------

### Memuat Ulang Diagram yang Ada di Slide (Python)

Source: https://developers.google.com/workspace/slides/api/guides/add-chart_hl=id

Contoh Python ini menunjukkan cara memuat ulang diagram yang ada di presentasi Google Slide untuk menyinkronkannya dengan data sumbernya di Google Spreadsheet. Ini menggunakan RefreshSheetsChartRequest dari Slides API.

```python
from google.slides.v1.models.refresh_sheets_chart_request import RefreshSheetsChartRequest

def refresh_chart_on_slide(presentation_id, object_id):
    """Memuat ulang diagram yang ada di slide."""
    request = RefreshSheetsChartRequest(object_id=object_id)
    # Gunakan Slides API client untuk mengirimkan permintaan ini
    # Misalnya: service.presentations().batchUpdate(presentationId=presentation_id, body={'requests': [request]}).execute()
```

--------------------------------

### Create Bulleted Text in Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=ja

This Python function demonstrates how to add bullet points to text within a shape in a Google Slides presentation. It uses the `google-api-python-client` library to authenticate and execute a batch update request, applying bullet presets to all text.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def create_bulleted_text(presentation_id, shape_id):
  """
  Run create_bulleted_text the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    slides_service = build("slides", "v1", credentials=creds)
    # Add arrow-diamond-disc bullets to all text in the shape.
    requests = [
        {
            "createParagraphBullets": {
                "objectId": shape_id,
                "textRange": {"type": "ALL"},
                "bulletPreset": "BULLET_ARROW_DIAMOND_DISC",
            }
        }
    ]

    # Execute the requests.
    body = {"requests": requests}
    response = (
        slides_service.presentations()
        .batchUpdate(presentationId=presentation_id, body=body)
        .execute()
    )
    print(f"Added bullets to text in shape with ID: {shape_id}")

    return response
  except HttpError as error:
    print(f"An error occurred: {error}")
    return error


if __name__ == "__main__":
  # Put the presentation_id and shape_id
  # to be submitted.
  create_bulleted_text(
      "1VD1xmi1-9DonI4zmCKENTzlVxIL5SdGGTmbHmnBjQ1E", "MyTextBox_9"
  )
```

--------------------------------

### Create Bulleted Text - Python

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=ar

Adds arrow-diamond-disc bullets to all text in a specified shape within a Google Slides presentation. This Python function uses google-auth and googleapiclient to authenticate and interact with the Slides API, executing a batch update.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def create_bulleted_text(presentation_id, shape_id):
  """
  Run create_bulleted_text the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    slides_service = build("slides", "v1", credentials=creds)
    # Add arrow-diamond-disc bullets to all text in the shape.
    requests = [
        {
            "createParagraphBullets": {
                "objectId": shape_id,
                "textRange": {"type": "ALL"},
                "bulletPreset": "BULLET_ARROW_DIAMOND_DISC",
            }
        }
    ]

    # Execute the requests.
    body = {"requests": requests}
    response = (
        slides_service.presentations()
        .batchUpdate(presentationId=presentation_id, body=body)
        .execute()
    )
    print(f"Added bullets to text in shape with ID: {shape_id}")

    return response
  except HttpError as error:
    print(f"An error occurred: {error}")
    return error


if __name__ == "__main__":
  # Put the presentation_id and shape_id
  # to be submitted.
  create_bulleted_text(

```

--------------------------------

### Toplu Güncelleme - Slides API (Python)

Source: https://developers.google.com/workspace/slides/api/guides/merge_hl=tr

Google Slides API'nin `batchUpdate` yöntemini kullanarak sunu boyunca birden çok metin değiştirme işlemini tek bir istekte gerçekleştirebilirsiniz. Bu, performansı artırır ve API çağrılarının sayısını azaltır.

```python
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

# Kimlik bilgilerinizi ve sunu kimliğinizi ayarlayın
SCOPES = ['https://www.googleapis.com/auth/presentations']
creds = Credentials.from_authorized_user_file('token.json', SCOPES)
service = build('slides', 'v1', credentials=creds)

presentation_id = 'YOUR_PRESENTATION_ID'

requests = [
    {
        'replaceAllText': {
            'containsText': {
                'text': '{{account-holder-name}}',
                'matchCase': False
            },
            'replaceText': 'John Doe'
        }
    },
    {
        'replaceAllText': {
            'containsText': {
                'text': '{{account-number}}',
                'matchCase': False
            },
            'replaceText': '123456789'
        }
    }
]

body = {
    'requests': requests
}

response = service.presentations().batchUpdate(presentationId=presentation_id, body=body).execute()
```

--------------------------------

### Add a Chart to a Google Slides Presentation using Python

Source: https://developers.google.com/workspace/slides/api/guides/add-chart

This Python snippet shows how to add a chart to a Google Slides presentation using the Google Slides API. It requires the Google API Python client library and proper authentication. The function takes the presentation ID and chart specifications as input to create and insert the chart.

```python
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build


def add_chart_to_presentation(presentation_id, chart_data):
    """
    Adds a chart to a Google Slides presentation.

    Args:
        presentation_id: The ID of the presentation to add the chart to.
        chart_data: A dictionary containing chart specifications.
    """
    # TODO(developer): Implement use case to add chart.
    # "slides.presentations.batchUpdate"

    # Assume service is already built and authenticated
    # service = build('slides', 'v1', credentials=creds)
    service = None # Placeholder for actual service object

    # Example chart data structure (this would be more complex in a real scenario)
    # chart_data = {
    #     "objectId": "myChartObjectId",
    #     "chartId": "myChartId",
    #     "chartSpec": {
    #         "title": "Sample Chart",
    #         "type": "BAR",
    #         "domain": {
    #             "id": "domainId",
    #             "name": "Categories"
    #         },
    #         "series": [
    #             {
    #                 "id": "seriesId",
    #                 "name": "Values",
    #                 "data": [
    #                     {"value": 10}, {"value": 20}, {"value": 15}
    #                 ]
    #             }
    #         ]
    #     }
    # }

    requests = []
    requests.append({
        'createShape': {
            'objectId': chart_data.get('objectId'),
            'shapeProperties': {},
            'placeholder': {
                'placeholderType': 'BODY'
            },
            'shapeType': 'TEXT_BOX', # Placeholder type, actual chart will replace
            'charts': [
                {
                    'chartId': chart_data.get('chartId'),
                    'spec': chart_data.get('chartSpec')
                }
            ]
        }
    })

    body = {
        'requests': requests
    }
    try:
        if service:
            response = service.presentations().batchUpdate(presentationId=presentation_id, body=body).execute()
            print(f"Chart added successfully. Response: {response}")
        else:
            print("Slides service not initialized. Skipping API call.")
    except Exception as e:
        print(f"An error occurred: {e}")

# Example usage (requires actual presentation_id and chart_data)
# presentation_id = 'YOUR_PRESENTATION_ID'
# chart_info = {
#     'objectId': 'uniqueChartObjectId123',
#     'chartId': 'uniqueChartId123',
#     'chartSpec': {
#         'title': 'Sales Data',
#         'type': 'COLUMN',
#         'domain': {
#             'id': 'domain1',
#             'name': 'Months'
#         },
#         'series': [
#             {
#                 'id': 'series1',
#                 'name': 'Revenue',
#                 'data': [
#                     {'value': 1000}, {'value': 1500}, {'value': 1200}, {'value': 1800}
#                 ]
#             }
#         ]
#     }
# }
# add_chart_to_presentation(presentation_id, chart_info)

```

--------------------------------

### Create Presentation - Python

Source: https://developers.google.com/workspace/slides/api/guides/presentations_hl=id

Creates a Google Slides presentation with a specified title using Python. This snippet utilizes the google-api-python-client library and requires appropriate Google Cloud credentials. It prints the ID of the created presentation and returns the presentation object or an HttpError.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def create_presentation(title):
  """
  Creates the Presentation the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/
  identity for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    service = build("slides", "v1", credentials=creds)

    body = {"title": title}
    presentation = service.presentations().create(body=body).execute()
    print(
        f"Created presentation with ID:{(presentation.get('presentationId'))}"
    )
    return presentation

  except HttpError as error:
    print(f"An error occurred: {error}")
    print("presentation not created")
    return error


if __name__ == "__main__":
  # Put the title of the presentation

  create_presentation("finalp")
```

--------------------------------

### Replace Shapes with Images in Google Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/merge

This Python snippet demonstrates how to replace shapes in a Google Slides presentation with images. It uses f-strings for formatted output and includes error handling for potential HttpErrors. The function takes presentation ID, image URL, and customer name as input.

```python
print(f"Created merged presentation with ID: {presentation_copy_id}")
print(f"Replaced {num_replacements} shapes with images")
except HttpError as error:
    print(f"An error occurred: {error}")
    print("Images is not merged")
    return error

return response

if __name__ == "__main__":
  # Put the template_presentation_id, image_url and customer_name

  image_merging(
      "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4",
      "https://www.google.com/images/branding/"
      "googlelogo/2x/googlelogo_color_272x92dp.png",
      "Fake Customer",
  )
```

--------------------------------

### Update Text Style in Google Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=id

This Python snippet demonstrates how to update the text style of a shape in a Google Slides presentation. It handles potential HTTP errors during the API call. The function takes presentation_id and shape_id as arguments.

```python
from googleapiclient.errors import HttpError

def text_style_update(presentation_id, shape_id):
    """Update the text style of a shape in a presentation.

    Args:
        presentation_id: ID of the presentation.
        shape_id: ID of the shape to update.

    Returns:
        An HttpError object or None.
    """
    # The ID of the presentation to update.
    # presentation_id = "YOUR_PRESENTATION_ID"

    # The ID of the shape to update.
    # shape_id = "YOUR_SHAPE_ID"

    # Initialize Slides API
    slides_service = build('slides', 'v1', developerKey='YOUR_API_KEY')

    requests = [
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "ALL_TEXT"  # Or specify a range like "FIXED_RANGE"
                },
                "style": {
                    "bold": True,
                    "italic": True
                },
                "fields": "bold,italic"
            }
        }
    ]

    body = {"requests": requests}

    try:
        response = (
            slides_service.presentations()
            .batchUpdate(presentationId=presentation_id, body=body)
            .execute()
        )
        print(f"Updated the text style for shape with ID:{shape_id}")

        return response
    except HttpError as error:
        print(f"An error occurred: {error}")
        return error


if __name__ == "__main__":
  # Put the presentation_id, shape_id of slides
  # to be submitted.
  text_style_update(
      "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4", "MyTextBox_9"
  )
```
```

--------------------------------

### Menambahkan Diagram Statis ke Slide (Python)

Source: https://developers.google.com/workspace/slides/api/guides/add-chart_hl=id

Contoh Python ini mendemonstrasikan cara menambahkan diagram sebagai gambar statis dari Google Spreadsheet ke presentasi Google Slide. Ini menggunakan Slides API dengan parameter LinkingMode yang diatur ke NOT_LINKED_IMAGE.

```python
from google.slides.v1.models.create_sheets_chart_request import CreateSheetsChartRequest
from google.slides.v1.models.embedded_object_position import EmbeddedObjectPosition
from google.slides.v1.models.not_linked_image_content_reference import NotLinkedImageContentReference
from google.slides.v1.models.sheets_chart_reference import SheetsChartReference
from google.slides.v1.models.size import Size

def add_static_chart_to_slide(presentation_id, spreadsheet_id, chart_id, slide_id):
    """Menambahkan diagram sebagai gambar statis dari Google Spreadsheet ke slide."""
    chart_reference = SheetsChartReference(spreadsheet_id=spreadsheet_id, chart_id=chart_id)
    content_reference = NotLinkedImageContentReference(sheets_chart_reference=chart_reference)
    position = EmbeddedObjectPosition(
        slide_location=slide_id,
        offset_left=100,
        offset_top=100,
        width=Size(magnitude=600, unit='PT'),
        height=Size(magnitude=400, unit='PT')
    )
    request = CreateSheetsChartRequest(
        content_reference=content_reference,
        position=position
    )
    # Gunakan Slides API client untuk mengirimkan permintaan ini
    # Misalnya: service.presentations().batchUpdate(presentationId=presentation_id, body={'requests': [request]}).execute()
```

--------------------------------

### Replace Text in Shape - Python

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=zh-tw

This Python snippet demonstrates how to replace existing text in a shape within a Google Slides presentation. It uses the `google-api-python-client` library to authenticate and interact with the Slides API. The function takes `presentation_id`, `shape_id`, and `replacement_text` as input and returns the API response or an error.

```python
creds, _ = google.auth.default()
# pylint: disable=maybe-no-member
try:
  slides_service = build("slides", "v1", credentials=creds)
  # Remove existing text in the shape, then insert new text.
  requests = []
  requests.append(
      {"deleteText": {"objectId": shape_id, "textRange": {"type": "ALL"}}}
  )
  requests.append(
      {
          "insertText": {
              "objectId": shape_id,
              "insertionIndex": 0,
              "text": replacement_text,
          }
      }
  )

  # Execute the requests.
  body = {"requests": requests}
  response = (
      slides_service.presentations()
      .batchUpdate(presentationId=presentation_id, body=body)
      .execute()
  )
  print(f"Replaced text in shape with ID: {shape_id}")
  return response
except HttpError as error:
  print(f"An error occurred: {error}")
  print("Text is not merged")
  return error


if __name__ == "__main__":
  # Put the presentation_id, shape_id and replacement_text
  simple_text_replace(
      "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4",
      "MyTextBox_6",
      "GWSpace_now",
  )
```

--------------------------------

### Create Textbox with Text in Python

Source: https://developers.google.com/workspace/slides/api/guides/add-shape_hl=he

This Python snippet shows how to create a textbox and insert text into it using the Google Slides API. It handles authentication and constructs the API requests for shape creation and text insertion.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def create_textbox_with_text(presentation_id, page_id):
  """
  Creates the textbox with text, the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    service = build("slides", "v1", credentials=creds)
    # Create a new square textbox, using the supplied element ID.
    element_id = "MyTextBox_10"
    pt350 = {"magnitude": 350, "unit": "PT"}
    requests = [
        {
            "createShape": {
                "objectId": element_id,
                "shapeType": "TEXT_BOX",
                "elementProperties": {
                    "pageObjectId": page_id,
                    "size": {"height": pt350, "width": pt350},
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": 350,
                        "translateY": 100,
                        "unit": "PT",
                    },
                },
            }
        },
        # Insert text into the box, using the supplied element ID.
        {
            "insertText": {
                "objectId": element_id,
                "insertionIndex": 0,
                "text": "New Box Text Inserted!",
            }
        },
    ]

    # Execute the request.

```

--------------------------------

### Replace Text in Shape (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=ru

This Python snippet demonstrates how to replace text within a specified shape in a Google Slides presentation. It includes error handling for HTTP requests and provides feedback on the operation's success or failure. Dependencies include the google-api-python-client library.

```python
print(f"Replaced text in shape with ID: {shape_id}")
return response
except HttpError as error:
    print(f"An error occurred: {error}")
    print("Text is not merged")
    return error

if __name__ == "__main__":
  # Put the presentation_id, shape_id and replacement_text
  simple_text_replace(
      "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4",
      "MyTextBox_6",
      "GWSpace_now",
  )
```

--------------------------------

### Create Image Replacement Request (Python)

Source: https://developers.google.com/workspace/slides/api/guides/merge

Constructs a request object for the Slides API to replace shapes containing specific text with an image from a given URL. It uses the `CENTER_INSIDE` method for image scaling.

```python
requests = []
requests.append({
    "replaceAllShapesWithImage": {
        "imageUrl": logo_url,
        "replaceMethod": "CENTER_INSIDE",
        "containsText": {
            "text": "{{company-logo}}",
            "matchCase": True,
        },
    }
})
```

--------------------------------

### Merge Text from Sheet to Slides Presentation (Python)

Source: https://developers.google.com/workspace/slides/api/guides/merge_hl=he

This Python code snippet demonstrates merging text data from a Google Sheet into a Google Slides presentation. It uses the Google API client libraries to read data from a specified sheet range, duplicate a template presentation, and then perform batch text replacements within the duplicated presentation. Error handling for API requests is included.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def text_merging(template_presentation_id, data_spreadsheet_id):
  """
  Run Text merging the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member

  try:
    service = build("slides", "v1", credentials=creds)
    sheets_service = build("sheets", "v4", credentials=creds)
    drive_service = build("drive", "v3", credentials=creds)
    # Use the Sheets API to load data, one record per row.
    data_range_notation = "Customers!A2:M6"
    sheets_response = (
        sheets_service.spreadsheets()
        .values()
        .get(spreadsheetId=data_spreadsheet_id, range=data_range_notation)
        .execute()
    )
    values = sheets_response.get("values")

    # For each record, create a new merged presentation.
    for row in values:
      customer_name = row[2]  # name in column 3
      case_description = row[5]  # case description in column 6
      total_portfolio = row[11]  # total portfolio in column 12

      # Duplicate the template presentation using the Drive API.
      copy_title = customer_name + " presentation"
      body = {"name": copy_title}
      drive_response = (
          drive_service.files()
          .copy(fileId=template_presentation_id, body=body)
          .execute()
      )
      presentation_copy_id = drive_response.get("id")

      # Create the text merge (replaceAllText) requests
      # for this presentation.
      requests = [
          {
              "replaceAllText": {
                  "containsText": {
                      "text": "{{customer-name}}",
                      "matchCase": True,
                  },
                  "replaceText": customer_name,
              }
          },
          {
              "replaceAllText": {
                  "containsText": {
                      "text": "{{case-description}}",
                      "matchCase": True,
                  },
                  "replaceText": case_description,
              }
          },
          {
              "replaceAllText": {
                  "containsText": {
                      "text": "{{total-portfolio}}",
                      "matchCase": True,
                  },
                  "replaceText": total_portfolio,
              }
          },
      ]

      # Execute the requests for this presentation.
      body = {"requests": requests}
      response = (
          service.presentations()
          .batchUpdate(presentationId=presentation_copy_id, body=body)
          .execute()
      )

      # Count the total number of replacements made.
      num_replacements = 0
      for reply in response.get("replies"):
        if reply.get("occurrencesChanged") is not None:
          num_replacements += reply.get("replaceAllText").get(
              "occurrencesChanged"
          )
      print(
          "Created presentation for "
          f"{customer_name} with ID: {presentation_copy_id}"
      )
      print(f"Replaced {num_replacements} text instances")

  except HttpError as error:
    print(f"An error occurred: {error}")
    return error


if __name__ == "__main__":
  # Put the template_presentation_id, data_spreadsheet_id
  # of slides

  text_merging(

```

--------------------------------

### Python: Text Merging in Google Slides

Source: https://developers.google.com/workspace/slides/api/guides/merge_hl=vi

This Python function uses the Google Slides API to perform text merging within a presentation. It reads data from a Google Sheet, duplicates a template presentation, and then replaces placeholders like '{{customer-name}}' with the corresponding data for each record. This enables the creation of personalized reports or documents.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def text_merging(template_presentation_id, data_spreadsheet_id):
  """
  Run Text merging the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member

  try:
    service = build("slides", "v1", credentials=creds)
    sheets_service = build("sheets", "v4", credentials=creds)
    drive_service = build("drive", "v3", credentials=creds)
    # Use the Sheets API to load data, one record per row.
    data_range_notation = "Customers!A2:M6"
    sheets_response =
        sheets_service.spreadsheets()
        .values()
        .get(spreadsheetId=data_spreadsheet_id, range=data_range_notation)
        .execute()
    values = sheets_response.get("values")

    # For each record, create a new merged presentation.
    for row in values:
      customer_name = row[2]  # name in column 3
      case_description = row[5]  # case description in column 6
      total_portfolio = row[11]  # total portfolio in column 12

      # Duplicate the template presentation using the Drive API.
      copy_title = customer_name + " presentation"
      body = {"name": copy_title}
      drive_response =
          drive_service.files()
          .copy(fileId=template_presentation_id, body=body)
          .execute()
      presentation_copy_id = drive_response.get("id")

      # Create the text merge (replaceAllText) requests
      # for this presentation.
      requests = [
          {
              "replaceAllText": {
                  "containsText": {
                      "text": "{{customer-name}}",
                      "matchCase": True,
                  },
                  "replaceText": customer_name,
              }
          },
          {
              "replaceAllText": {
                  "containsText": {
                      "text": "{{case-description}}",
                      "matchCase": True,
                  },
                  "replaceText": case_description,
              }
          },
          {
              "replaceAllText": {
                  "containsText": {
                      "text": "{{total-portfolio}}",
                      "matchCase": True,
                  },
                  "replaceText": total_portfolio,
              }
          },
      ]

      # Execute the requests for this presentation.
      body = {"requests": requests}
      response =
          service.presentations()
          .batchUpdate(presentationId=presentation_copy_id, body=body)
          .execute()

      # Count the total number of replacements made.
      num_replacements = 0
      for reply in response.get("replies"):
        if reply.get("occurrencesChanged") is not None:
          num_replacements += reply.get("replaceAllText").get(
              "occurrencesChanged"
          )
      print(
          "Created presentation for "
          f"{customer_name} with ID: {presentation_copy_id}"
      )
      print(f"Replaced {num_replacements} text instances")

  except HttpError as error:
    print(f"An error occurred: {error}")
    return error


if __name__ == "__main__":
  # Put the template_presentation_id, data_spreadsheet_id

```

--------------------------------

### Reemplazar todo el texto en una presentación (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=es

Utiliza `ReplaceAllTextRequest` para buscar y reemplazar texto de forma global en toda la presentación. Este método es parte de `batchUpdate` y permite modificar el contenido de manera eficiente. Requiere la biblioteca cliente de Google Slides API.

```python
from google.slides.v1.models.requests import ReplaceAllTextRequest

requests = [
    ReplaceAllTextRequest(replace_text='nuevo texto', contains_text='texto antiguo')
]

body = {'requests': requests}
service.presentations().batchUpdate(presentationId='PRESENTATION_ID', body=body).execute()
```

--------------------------------

### Create Presentation - Python

Source: https://developers.google.com/workspace/slides/api/guides/presentations_hl=pl

This Python snippet shows how to create a Google Slides presentation. It utilizes the `google-api-python-client` library and authenticates using default credentials. The function takes a title as input, builds the request body, and executes the presentation creation. It prints the ID of the created presentation or an error message if an `HttpError` occurs.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def create_presentation(title):
  """
  Creates the Presentation the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for your application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    service = build("slides", "v1", credentials=creds)

    body = {"title": title}
    presentation = service.presentations().create(body=body).execute()
    print(
        f"Created presentation with ID:{(presentation.get('presentationId'))}"
    )
    return presentation

  except HttpError as error:
    print(f"An error occurred: {error}")
    print("presentation not created")
    return error


if __name__ == "__main__":
  # Put the title of the presentation

  create_presentation("finalp")
```

--------------------------------

### Menambahkan Diagram Tertaut ke Slide (Python)

Source: https://developers.google.com/workspace/slides/api/guides/add-chart_hl=id

Contoh Python ini menunjukkan cara menambahkan diagram yang tertaut dari Google Spreadsheet ke presentasi Google Slide. Ini memerlukan cakupan otorisasi yang sesuai dan menggunakan Slides API untuk membuat permintaan.

```python
from google.slides.v1.models.create_sheets_chart_request import CreateSheetsChartRequest
from google.slides.v1.models.embedded_object_position import EmbeddedObjectPosition
from google.slides.v1.models.linked_content_reference import LinkedContentReference
from google.slides.v1.models.sheets_chart_reference import SheetsChartReference
from google.slides.v1.models.size import Size
from google.slides.v1.models.url_link import UrlLink

def add_linked_chart_to_slide(presentation_id, spreadsheet_id, chart_id, slide_id):
    """Menambahkan diagram tertaut dari Google Spreadsheet ke slide."""
    chart_reference = SheetsChartReference(spreadsheet_id=spreadsheet_id, chart_id=chart_id)
    content_reference = LinkedContentReference(sheets_chart_reference=chart_reference)
    position = EmbeddedObjectPosition(
        slide_location=slide_id,
        offset_left=100,
        offset_top=100,
        width=Size(magnitude=600, unit='PT'),
        height=Size(magnitude=400, unit='PT')
    )
    request = CreateSheetsChartRequest(
        content_reference=content_reference,
        position=position
    )
    # Gunakan Slides API client untuk mengirimkan permintaan ini
    # Misalnya: service.presentations().batchUpdate(presentationId=presentation_id, body={'requests': [request]}).execute()
```

--------------------------------

### Slides Simple Text Replace API (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling

Shows how to replace text in a shape using the Google Slides API with the Python client library.

```APIDOC
## POST /v1/presentations/{presentationId}:batchUpdate

### Description
This endpoint allows you to perform batch updates on a Google Slides presentation, including replacing text within shapes.

### Method
POST

### Endpoint
`https://slides.googleapis.com/v1/presentations/{presentationId}:batchUpdate`

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to update.

#### Query Parameters
None

#### Request Body
- **requests** (array of `Request` object) - Required - A list of requests to perform on the presentation.
  - **deleteText** (object) - Specifies a request to delete text.
    - **objectId** (string) - Required - The object ID of the shape containing the text to delete.
    - **textRange** (object) - Required - The range of text to delete.
      - **type** (string) - Required - The type of text range to delete (e.g., 'ALL').
  - **insertText** (object) - Specifies a request to insert text.
    - **objectId** (string) - Required - The object ID of the shape where the text should be inserted.
    - **insertionIndex** (integer) - Required - The index at which to insert the text.
    - **text** (string) - Required - The text to insert.

### Request Example
```python
from googleapiclient.discovery import build

# ... authentication setup ...

sidesService = build('slides', 'v1', credentials=credentials)

presentation_id = 'YOUR_PRESENTATION_ID'
shape_id = 'YOUR_SHAPE_ID'
replacement_text = 'New text content'

requests = [
    {
        'deleteText': {
            'objectId': shape_id,
            'textRange': {
                'type': 'ALL'
            }
        }
    },
    {
        'insertText': {
            'objectId': shape_id,
            'insertionIndex': 0,
            'text': replacement_text
        }
    }
]

body = {
    'requests': requests
}

response = slidesService.presentations()
response.batchUpdate(presentationId=presentation_id, body=body).execute()
print(f'Replaced text in shape with ID: {shape_id}')
```

### Response
#### Success Response (200)
- **presentationId** (string) - The ID of the presentation.
- **replies** (array) - A list of replies for the batch update request.

#### Response Example
```json
{
  "presentationId": "YOUR_PRESENTATION_ID",
  "replies": [
    {
      "updateShapeWithText": {
        "objectId": "YOUR_SHAPE_ID"
      }
    }
  ]
}
```
```

--------------------------------

### Copy Presentation in Python using Drive API

Source: https://developers.google.com/workspace/slides/api/guides/presentations_hl=es-419

This Python function copies a Google Slides presentation using the Google Drive API (v3). It authenticates using default credentials and handles potential HTTP errors during the copy process, returning the ID of the new presentation.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def copy_presentation(presentation_id, copy_title):
  """
  Creates the copy Presentation the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """

  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    drive_service = build("drive", "v3", credentials=creds)
    body = {"name": copy_title}
    drive_response = (
        drive_service.files().copy(fileId=presentation_id, body=body).execute()
    )
    presentation_copy_id = drive_response.get("id")

  except HttpError as error:
    print(f"An error occurred: {error}")
    print("Presentations  not copied")
    return error

  return presentation_copy_id

```

--------------------------------

### Create Bulleted Text in Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=bn

Provides a Python function to add 'arrow-diamond-disc' bullets to all text within a specified shape in a Google Slides presentation. It utilizes `google-auth` for authentication and `googleapiclient.discovery.build` to interact with the Slides API v1. Error handling for `HttpError` is included.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def create_bulleted_text(presentation_id, shape_id):
  """
  Run create_bulleted_text the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    slides_service = build("slides", "v1", credentials=creds)
    # Add arrow-diamond-disc bullets to all text in the shape.
    requests = [
        {
            "createParagraphBullets": {
                "objectId": shape_id,
                "textRange": {"type": "ALL"},
                "bulletPreset": "BULLET_ARROW_DIAMOND_DISC",
            }
        }
    ]

    # Execute the requests.
    body = {"requests": requests}
    response = (
        slides_service.presentations()
        .batchUpdate(presentationId=presentation_id, body=body)
        .execute()
    )
    print(f"Added bullets to text in shape with ID: {shape_id}")

    return response
  except HttpError as error:
    print(f"An error occurred: {error}")
    return error


if __name__ == "__main__":

```

--------------------------------

### Create Textbox with Text in Python

Source: https://developers.google.com/workspace/slides/api/guides/add-shape_hl=ja

This Python snippet demonstrates how to create a textbox and insert text into it using the Google Slides API. It utilizes the `batchUpdate` method to send a list of requests. Error handling for HTTP requests is included.

```python
body = {"requests": requests}
response = (
    service.presentations()
    .batchUpdate(presentationId=presentation_id, body=body)
    .execute()
)
create_shape_response = response.get("replies")[0].get("createShape")
print(f"Created textbox with ID:{(create_shape_response.get('objectId'))}")
except HttpError as error:
    print(f"An error occurred: {error}")

return error

return response


if __name__ == "__main__":
  # Put the presentation_id, Page_id of slides whose list needs
  # to be submitted.
  create_textbox_with_text(
      "12SQU9Ik-ShXecJoMtT-LlNwEPiFR7AadnxV2KiBXCnE", "Myfirstpage"
  )
```

--------------------------------

### Copy Presentation using Google Drive API - Python

Source: https://developers.google.com/workspace/slides/api/guides/presentations_hl=pt-br

This Python snippet copies a Google Slides presentation. It uses the `google-auth` library for authentication and `google-api-python-client` to interact with the Drive API. The function requires the presentation ID and the new title for the copy. Error handling for API calls is included.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def copy_presentation(presentation_id, copy_title):
  """
  Creates the copy Presentation the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """

  creds, _ = google.auth.default()
  try:
    drive_service = build("drive", "v3", credentials=creds)
    body = {"name": copy_title}
    drive_response = (
        drive_service.files().copy(fileId=presentation_id, body=body).execute()
    )
    presentation_copy_id = drive_response.get("id")

  except HttpError as error:
    print(f"An error occurred: {error}")
    print("Presentations  not copied")
    return error

  return presentation_copy_id
```

--------------------------------

### Install Google Slides API Client Library for Python

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=ko

Instructions for installing the Google API client library for Python to use with the Google Slides API. This includes system requirements and managed/direct installation methods.

```APIDOC
## Install Google Slides API Client Library for Python

### System Requirements

*   Operating System:
    *   Linux
    *   macOS X
    *   Windows
*   Python 2.7+ for v1 client libraries. Python 3.7+ for v2 client libraries.

### Client Library Installation

You can install the Python client library using a package manager or by downloading it directly.

#### Managed Installation

Install using pip or setuptools (you may need to run `sudo` first).

*   **pip (preferred):**
    ```bash
    pip install --upgrade google-api-python-client
    ```

*   **Setuptools:**
    ```bash
    easy_install --upgrade google-api-python-client
    ```

#### Direct Installation

1.  Download the latest client library for Python.
2.  Unzip the code.
3.  Install:
    ```bash
    python setup.py install
    ```

### App Engine

The Python client library is not pre-installed in the App Engine Python runtime environment. You need to copy it into your application like any other third-party library.
```

--------------------------------

### Create Slide - Python

Source: https://developers.google.com/workspace/slides/api/guides/create-slide_hl=ko

Creates a new slide in a Google Slides presentation using the Python client library. This function authenticates using Google authentication and logs the ID of the newly created slide. It also includes basic error handling for `HttpError`.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def create_slide(presentation_id, page_id):
  """
  Creates the Presentation the user has access to.
  
```

--------------------------------

### Python: Update Text Style

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=ar

This Python snippet demonstrates how to update the text style of a shape in a Google Slide. It includes handling potential HTTP errors during the API call. This function takes presentation ID and shape ID as input.

```python
except HttpError as error:
    print(f"An error occurred: {error}")
    return error


if __name__ == "__main__":
  # Put the presentation_id, shape_id of slides
  # to be submitted.
  text_style_update(
      "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4", "MyTextBox_9"
  )
```

--------------------------------

### Create Slide and Handle Errors in Python

Source: https://developers.google.com/workspace/slides/api/guides/create-slide_hl=ru

This Python snippet demonstrates how to create a slide using the Slides API and capture the response. It includes error handling for HttpError, printing the created slide's object ID or an error message. It depends on the google-api-python-client library.

```python
create_slide_response = response.get("replies")[0].get("createSlide")
print(f"Created slide with ID: {(create_slide_response.get('objectId'))}")
except HttpError as error:
    print(f"An error occurred: {error}")
    print("Slides not created")
    return error

return response

if __name__ == "__main__":
  create_slide("12SQU9Ik-ShXecJoMtT-LlNwEPiFR7AadnxV2KiBXCnE", "My4ndpage")
```

--------------------------------

### Create Slide (Python)

Source: https://developers.google.com/workspace/slides/api/guides/create-slide_hl=ja

Python code to create a new slide in a Google Slides presentation using the googleapiclient library.

```APIDOC
## POST /v1/presentations/{presentationId}:batchUpdate

### Description
Creates a new slide in a Google Slides presentation using Python. This function utilizes the `googleapiclient.discovery` module to build a Slides API service object and execute a `batchUpdate` request to create a slide.

### Method
POST

### Endpoint
/v1/presentations/{presentationId}:batchUpdate

### Parameters
#### Path Parameters
- **presentation_id** (string) - Required - The ID of the presentation to modify.

#### Query Parameters
None

#### Request Body
- **requests** (list) - Required - A list of request dictionaries, including the `createSlide` definition.
  - **createSlide** (dict) - Defines the new slide's properties.
    - **objectId** (string) - Required - A unique identifier for the new slide.
    - **insertionIndex** (integer) - Required - The position (0-based index) where the slide will be inserted.
    - **slideLayoutReference** (dict) - Specifies the layout of the new slide.
      - **predefinedLayout** (string) - Required - The name of a predefined slide layout (e.g., 'TITLE_AND_TWO_COLUMNS').

### Request Example
```python
import google.auth
from googleapiclient.discovery import build

# Assuming credentials are set up and authorized
creds, _ = google.auth.default()
service = build('slides', 'v1', credentials=creds)

presentation_id = 'YOUR_PRESENTATION_ID'
page_id = 'unique_slide_object_id'

requests = [
    {
        'createSlide': {
            'objectId': page_id,
            'insertionIndex': 1,
            'slideLayoutReference': {
                'predefinedLayout': 'TITLE_AND_TWO_COLUMNS'
            }
        }
    }
]

body = {
    'requests': requests
}

response = service.presentations().batchUpdate(
    presentationId=presentation_id, body=body).execute()

# Process the response...
```

### Response
#### Success Response (200)
- **replies** (list) - A list of dictionaries, each representing the result of a request.
  - **createSlide** (dict) - Contains information about the created slide.
    - **objectId** (string) - The ID of the newly created slide.

#### Response Example
```json
{
  "replies": [
    {
      "createSlide": {
        "objectId": "newly_created_slide_id_abc"
      }
    }
  ]
}
```
```

--------------------------------

### Create Slide using Google Slides API (Python)

Source: https://developers.google.com/workspace/slides/api/guides/create-slide_hl=ru

This snippet shows how to create a slide in a Google Slides presentation using Python. It requires the `google-api-python-client` library and pre-authorized user credentials. The function takes `presentation_id` and `page_id` as input and returns the API response.

```python
from googleapiclient.discovery import build
from google.auth import default

def create_slide(presentation_id: str, page_id: str) -> dict:
  """
  Creates the Presentation the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = default()
  # pylint: disable=maybe-no-member
  try:
    service = build("slides", "v1", credentials=creds)
    # Add a slide at index 1 using the predefined
    # 'TITLE_AND_TWO_COLUMNS' layout and the ID page_id.
    requests = [
        {
            "createSlide": {
                "objectId": page_id,
                "insertionIndex": "1",
                "slideLayoutReference": {
                    "predefinedLayout": "TITLE_AND_TWO_COLUMNS"
                },
            }
        }
    ]

    # If you wish to populate the slide with elements,
    # add element create requests here, using the page_id.

    # Execute the request.
    body = {"requests": requests}
    response = (
        service.presentations()
        .batchUpdate(presentationId=presentation_id, body=body)
        .execute()
    )
    return response
  except Exception as e:
    print(f"An error occurred: {e}")
    return {}

```

--------------------------------

### Update Text Style - Python

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=es

This Python function demonstrates how to update the text style of a shape in a Google Slides presentation. It applies bold and italic formatting, changes font properties like family, size, and color, and adds a hyperlink to a specified text range. It utilizes the google-api-python-client library and requires Google Cloud authentication credentials.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def text_style_update(presentation_id, shape_id):
  """
  create_sheets_chart the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    service = build("slides", "v1", credentials=creds)
    # Update the text style so that the first 5 characters are bolded
    # and italicized, the next 5 are displayed in blue 14 pt Times
    # New Roman font, and the next 5 are hyperlinked.
    requests = [
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 0,
                    "endIndex": 5,
                },
                "style": {"bold": True, "italic": True},
                "fields": "bold,italic",
            }
        },
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 5,
                    "endIndex": 10,
                },
                "style": {
                    "fontFamily": "Times New Roman",
                    "fontSize": {"magnitude": 14, "unit": "PT"},
                    "foregroundColor": {
                        "opaqueColor": {
                            "rgbColor": {
                                "blue": 1.0,
                                "green": 0.0,
                                "red": 0.0,
                            }
                        }
                    },
                },
                "fields": "foregroundColor,fontFamily,fontSize",
            }
        },
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 10,
                    "endIndex": 15,
                },
                "style": {
                    "link": {
                        "url": "www.example.com"
                    }
                },
                "fields": "link",
            }
        },
    ]

    body = {"requests": requests}
    response = service.presentations().batchUpdate(presentationId=presentation_id, body=body).execute()
    print(f"Updated text style for shape {shape_id}")
    return response
  except HttpError as error:
    print(f"An API error occurred: {error}")
    return None

```

--------------------------------

### Create Textbox with Text - Python

Source: https://developers.google.com/workspace/slides/api/guides/add-shape_hl=vi

This Python snippet demonstrates how to create a textbox and insert text into it using the Google Slides API. It utilizes the batchUpdate method with 'createShape' and 'insertText' requests. Error handling for HTTP requests is included.

```python
from googleapiclient.errors import HttpError

def create_textbox_with_text(presentation_id, page_id):
    # The ID of the presentation to update.
    # presentation_id = "YOUR_PRESENTATION_ID"

    # The ID of the page where the textbox will be created.
    # page_id = "YOUR_PAGE_ID"

    requests = [
        {
            "createShape": {
                "objectId": "New Box 1",
                "shapeType": "TEXT_BOX",
                "rect": {
                    "upperLeft": {
                        "x": {
                            "fraction": 0.1
                        },
                        "y": {
                            "fraction": 0.1
                        }
                    },
                    "bottomRight": {
                        "x": {
                            "fraction": 0.9
                        },
                        "y": {
                            "fraction": 0.9
                        }
                    }
                }
            }
        },
        {
            "insertText": {
                "objectId": "New Box 1",
                "text": "New Box Text Inserted!",
                "insertionIndex": 0
            }
        },
    ]

    # See https://developers.google.com/slides/samples/create-presentation#batch_update_a_presentation
    body = {"requests": requests}
    try:
        response = (
            service.presentations()
            .batchUpdate(presentationId=presentation_id, body=body)
            .execute()
        )
        create_shape_response = response.get("replies")[0].get("createShape")
        print(f"Created textbox with ID:{(create_shape_response.get('objectId'))}")
    except HttpError as error:
        print(f"An error occurred: {error}")

        return error

    return response


if __name__ == "__main__":
  # Put the presentation_id, Page_id of slides whose list needs
  # to be submitted.
  create_textbox_with_text(
      "12SQU9Ik-ShXecJoMtT-LlNwEPiFR7AadnxV2KiBXCnE", "Myfirstpage"
  )

```

--------------------------------

### Text Merging with Google Slides API (Python)

Source: https://developers.google.com/workspace/slides/api/guides/merge_hl=es-419

This Python snippet illustrates text merging in Google Slides. It fetches data from a Google Sheet, duplicates a template presentation for each record, and uses the Slides API to replace placeholders like '{{customer-name}}', '{{case-description}}', and '{{total-portfolio}}' with the corresponding data. It requires google-auth and google-api-python-client libraries.

```python
def text_merging(template_presentation_id, data_spreadsheet_id):
  """
  Run Text merging the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member

  try:
    service = build("slides", "v1", credentials=creds)
    sheets_service = build("sheets", "v4", credentials=creds)
    drive_service = build("drive", "v3", credentials=creds)
    # Use the Sheets API to load data, one record per row.
    data_range_notation = "Customers!A2:M6"
    sheets_response = (
        sheets_service.spreadsheets()
        .values()
        .get(spreadsheetId=data_spreadsheet_id, range=data_range_notation)
        .execute()
    )
    values = sheets_response.get("values")

    # For each record, create a new merged presentation.
    for row in values:
      customer_name = row[2]  # name in column 3
      case_description = row[5]  # case description in column 6
      total_portfolio = row[11]  # total portfolio in column 12

      # Duplicate the template presentation using the Drive API.
      copy_title = customer_name + " presentation"
      body = {"name": copy_title}
      drive_response = (
          drive_service.files()
          .copy(fileId=template_presentation_id, body=body)
          .execute()
      )
      presentation_copy_id = drive_response.get("id")

      # Create the text merge (replaceAllText) requests
      # for this presentation.
      requests = [
          {
              "replaceAllText": {
                  "containsText": {
                      "text": "{{customer-name}}",
                      "matchCase": True,
                  },
                  "replaceText": customer_name,
              }
          },
          {
              "replaceAllText": {
                  "containsText": {
                      "text": "{{case-description}}",
                      "matchCase": True,
                  },
                  "replaceText": case_description,
              }
          },
          {
              "replaceAllText": {
                  "containsText": {
                      "text": "{{total-portfolio}}",
                      "matchCase": True,
                  },
                  "replaceText": total_portfolio,
              }
          },
      ]

      # Execute the requests for this presentation.
      body = {"requests": requests}
      response = (
          service.presentations()
          .batchUpdate(presentationId=presentation_copy_id, body=body)
          .execute()
      )

      # Count the total number of replacements made.
      num_replacements = 0
      for reply in response.get("replies"):
        if reply.get("occurrencesChanged") is not None:
          num_replacements += reply.get("replaceAllText").get(
              "occurrencesChanged"
          )
      print(
          "Created presentation for "
          f"{customer_name} with ID: {presentation_copy_id}"
      )
      print(f"Replaced {num_replacements} text instances")

  except HttpError as error:
    print(f"An error occurred: {error}")
    return error


if __name__ == "__main__":
```

--------------------------------

### Python: Simple Text Replace

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=ru

This Python function `simple_text_replace` demonstrates how to replace text within a shape in a Google Slides presentation using the Slides API.

```APIDOC
## POST /v1/presentations/{presentationId}:batchUpdate

### Description
Replaces the existing text content of a specified shape within a Google Slides presentation with new text. This operation first deletes all text in the shape and then inserts the new text at the beginning.

### Method
POST

### Endpoint
`https://slides.googleapis.com/v1/presentations/{presentationId}:batchUpdate`

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation.

#### Request Body
- **requests** (array) - Required - A list of requests to be executed.
  - **deleteText** (object) - Request to delete text from a shape.
    - **objectId** (string) - Required - The ID of the object (shape) to delete text from.
    - **textRange** (object) - Required - The range of text to delete.
      - **type** (string) - Required - Specifies the text range to delete. Use 'ALL' to delete all text.
  - **insertText** (object) - Request to insert text into a shape.
    - **objectId** (string) - Required - The ID of the object (shape) to insert text into.
    - **insertionIndex** (integer) - Required - The index at which to insert the text.
    - **text** (string) - Required - The text to insert.

### Request Example
```python
# Assuming 'slides_service' is an authenticated Google_Service_Slides object
# and 'presentation_id', 'shape_id', and 'replacement_text' are defined.

requests = [
    {
        'deleteText': {
            'objectId': shape_id,
            'textRange': {
                'type': 'ALL'
            }
        }
    },
    {
        'insertText': {
            'objectId': shape_id,
            'insertionIndex': 0,
            'text': replacement_text
        }
    }
]

batch_update_request = {
    'requests': requests
}

response = slides_service.presentations().batchUpdate(
    presentationId=presentation_id, body=batch_update_request).execute()

print(f'Replaced text in shape with ID: {shape_id}')
```

### Response
#### Success Response (200)
- **presentationId** (string) - The ID of the presentation.
- **replies** (array) - A list of replies for the batch update, corresponding to the requests.

#### Response Example
```json
{
  "presentationId": "presentationId",
  "replies": [
    {},
    {}
  ]
}
```
```

--------------------------------

### Replace Text in Shape (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=ja

This Python snippet demonstrates how to replace existing text within a specified shape in a Google Slides presentation. It utilizes the `google-api-python-client` library for authentication and API calls. The function takes presentation ID, shape ID, and replacement text as input and returns the API response or an error.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def simple_text_replace(presentation_id, shape_id, replacement_text):
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    slides_service = build("slides", "v1", credentials=creds)
    # Remove existing text in the shape, then insert new text.
    requests = []
    requests.append(
        {"deleteText": {"objectId": shape_id, "textRange": {"type": "ALL"}}}
    )
    requests.append(
        {
            "insertText": {
                "objectId": shape_id,
                "insertionIndex": 0,
                "text": replacement_text,
            }
        }
    )

    # Execute the requests.
    body = {"requests": requests}
    response = (
        slides_service.presentations()
        .batchUpdate(presentationId=presentation_id, body=body)
        .execute()
    )
    print(f"Replaced text in shape with ID: {shape_id}")
    return response
  except HttpError as error:
    print(f"An error occurred: {error}")
    print("Text is not merged")
    return error


if __name__ == "__main__":
  # Put the presentation_id, shape_id and replacement_text
  simple_text_replace(
      "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4",
      "MyTextBox_6",
      "GWSpace_now",
  )

```

--------------------------------

### Update Text Style in Google Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=ru

This Python snippet demonstrates how to update the text style of a shape within a Google Slides presentation. It utilizes the `batchUpdate` method of the Slides API. Ensure you have the necessary API client libraries installed and authenticated.

```Python
response = service.presentations().batchUpdate(presentationId=presentation_id, body=body).execute()
print(f"Updated the text style for shape with ID: {shape_id}")

return response
except HttpError as error:
    print(f"An error occurred: {error}")
    return error


if __name__ == "__main__":
  # Put the presentation_id, shape_id of slides
  # to be submitted.
  text_style_update(
      "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4", "MyTextBox_9"
  )
```

--------------------------------

### Update Text Style in Google Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=pt-br

This Python snippet demonstrates how to update the text style of a shape in a Google Slides presentation using the Slides API. It handles making requests to the API, executing them, and printing the response or any errors encountered. It requires the `google-api-python-client` library.

```python
from googleapiclient.errors import HttpError

def text_style_update(presentation_id, shape_id):
    # Assume 'service' is an authorized Slides API service object.
    # Assume 'requests' is a list of formatting requests.
    body = {"requests": requests}
    try:
        response = (
            service.presentations()
            .batchUpdate(presentationId=presentation_id, body=body)
            .execute()
        )
        print(f"Updated the text style for shape with ID:{shape_id}")
        return response
    except HttpError as error:
        print(f"An error occurred: {error}")
        return error

if __name__ == "__main__":
    # Put the presentation_id, shape_id of slides
    # to be submitted.
    text_style_update(
        "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4", "MyTextBox_9"
    )
```
```

--------------------------------

### Create Slide in Python

Source: https://developers.google.com/workspace/slides/api/guides/create-slide_hl=ru

This Python snippet demonstrates how to create a slide using the Google Workspace Slides API. It includes error handling for HttpError and returns the error object if creation fails. It's designed to be called with a presentation ID and a page ID.

```python
except HttpError as error:
    print(f"An error occurred: {error}")
    print("Slides not created")
    return error

return response

if __name__ == "__main__":
  # Put the presentation_id, Page_id of slides whose list needs
  # to be submitted.
  create_slide("12SQU9Ik-ShXecJoMtT-LlNwEPiFR7AadnxV2KiBXCnE", "My4ndpage")
```

--------------------------------

### Create Image in Google Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/add-image_hl=ru

This Python snippet demonstrates how to create an image within a Google Slides presentation. It handles the creation response and potential errors, printing the new image's ID or an error message. It requires the `google-api-python-client` library and appropriate authentication.

```python
print(f"Created image with ID: {(create_image_response.get('objectId'))}")
return response
except HttpError as error:
    print(f"An error occurred: {error}")
    print("Images not created")
    return error

if __name__ == "__main__":
  # Put the presentation_id, Page_id of slides whose list needs
  # to be submitted.
  create_image("12SQU9Ik-ShXecJoMtT-LlNwEPiFR7AadnxV2KiBXCnE", "My2ndpage")
```

--------------------------------

### Merge Images into Presentation - Python

Source: https://developers.google.com/workspace/slides/api/guides/merge_hl=de

This Python function demonstrates how to merge images into a Google Slides presentation. It utilizes the Google APIs client library to build services for Slides and Drive. The function duplicates a template presentation, creates requests to replace specific shapes with images using provided URLs, executes these requests via batchUpdate, and reports the number of replacements.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def image_merging(template_presentation_id, image_url, customer_name):
  """image_merging require template_presentation_id,
  image_url and customer_name
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    slides_service = build("slides", "v1", credentials=creds)
    drive_service = build("drive", "v3", credentials=creds)
    logo_url = image_url

    customer_graphic_url = image_url

    # Duplicate the template presentation using the Drive API.
    copy_title = customer_name + " presentation"
    drive_response = (
        drive_service.files()
        .copy(fileId=template_presentation_id, body={"name": copy_title})
        .execute()
    )
    presentation_copy_id = drive_response.get("id")

    # Create the image merge (replaceAllShapesWithImage) requests.
    requests = []
    requests.append(
        {
            "replaceAllShapesWithImage": {
                "imageUrl": logo_url,
                "replaceMethod": "CENTER_INSIDE",
                "containsText": {
                    "text": "{{company-logo}}",
                    "matchCase": True,
                },
            }
        }
    )
    requests.append(
        {
            "replaceAllShapesWithImage": {
                "imageUrl": customer_graphic_url,
                "replaceMethod": "CENTER_INSIDE",
                "containsText": {
                    "text": "{{customer-graphic}}",
                    "matchCase": True,
                },
            }
        }
    )

    # Execute the requests.
    body = {"requests": requests}
    response = (
        slides_service.presentations()
        .batchUpdate(presentationId=presentation_copy_id, body=body)
        .execute()
    )

    # Count the number of replacements made.
    num_replacements = 0

    for reply in response.get("replies"):
      # add below line

      if reply.get("occurrencesChanged") is not None:
        # end tag
        num_replacements += reply.get("replaceAllShapesWithImage").get(
            "occurrencesChanged"
        )

    print(f"Created merged presentation with ID:{presentation_copy_id}")
    print(f"Replaced {num_replacements} shapes with images")
  except HttpError as error:
    print(f"An error occurred: {error}")
    print("Images is not merged")
    return error

  return response


if __name__ == "__main__":
  # Put the template_presentation_id, image_url and customer_name

  image_merging(
      "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4",
      "https://www.google.com/images/branding/"\
      "googlelogo/2x/googlelogo_color_272x92dp.png",
      "Fake Customer",
  )

```

--------------------------------

### Build Slides and Drive Service Clients (Python)

Source: https://developers.google.com/workspace/slides/api/guides/merge

Initializes service clients for Google Slides and Google Drive APIs using provided credentials. This is a prerequisite for making any API calls.

```python
slides_service = build("slides", "v1", credentials=creds)
drive_service = build("drive", "v3", credentials=creds)
```

--------------------------------

### Replace Text in Shape using Google Slides API (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=fr

This Python snippet demonstrates how to replace existing text within a specified shape in a Google Slides presentation. It utilizes the `google-api-python-client` library and requires authentication. The function takes the presentation ID, shape ID, and the new text as input, and returns the API response.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def simple_text_replace(presentation_id, shape_id, replacement_text):
  """
  Run simple_text_replace the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    slides_service = build("slides", "v1", credentials=creds)
    # Remove existing text in the shape, then insert new text.
    requests = []
    requests.append(
        {"deleteText": {"objectId": shape_id, "textRange": {"type": "ALL"}}}
    )
    requests.append(
        {
            "insertText": {
                "objectId": shape_id,
                "insertionIndex": 0,
                "text": replacement_text,
            }
        }
    )

    # Execute the requests.
    body = {"requests": requests}
    response = (
        slides_service.presentations()
        .batchUpdate(presentationId=presentation_id, body=body)
        .execute()
    )
    print(f"Replaced text in shape with ID: {shape_id}")
    return response
  except HttpError as error:
    print(f"An error occurred: {error}")
    print("Text is not merged")
    return error


if __name__ == "__main__":
  # Put the presentation_id, shape_id and replacement_text
  simple_text_replace(
      "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4",
      "MyTextBox_6",
      "GWSpace_now",
  )

```

--------------------------------

### Update text style in a presentation (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling

This Python snippet demonstrates how to update the text style of a specific shape within a Google Slides presentation. It requires the presentation ID and shape ID as input. The function is part of the Google Slides API interaction for text formatting.

```python
print(f"An error occurred: {error}")
return error

if __name__ == "__main__":
  # Put the presentation_id, shape_id of slides
  # to be submitted.
  text_style_update(
      "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4", "MyTextBox_9"
  )
```

--------------------------------

### Create Linked Sheets Chart in Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/add-chart_hl=fr

This Python snippet demonstrates embedding a Google Sheets chart into a Google Slides presentation using the Slides API. It constructs a `createSheetsChart` request, specifying the chart's ID, spreadsheet details, linking mode, and element properties for placement and size. The code utilizes the `google-api-python-client` library.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def create_sheets_chart(
    presentation_id, page_id, spreadsheet_id, sheet_chart_id
):
  """
  create_sheets_chart the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    slides_service = build("slides", "v1", credentials=creds)
    # Embed a Sheets chart (indicated by the spreadsheet_id and
    # sheet_chart_id) onto a page in the presentation.
    # Setting the linking mode as "LINKED" allows the
    # chart to be refreshed if the Sheets version is updated.

    emu4m = {"magnitude": 4000000, "unit": "EMU"}

    presentation_chart_id = "MyEmbeddedChart"
    requests = [
        {
            "createSheetsChart": {
                "objectId": presentation_chart_id,
                "spreadsheetId": spreadsheet_id,
                "chartId": sheet_chart_id,
                "linkingMode": "LINKED",
                "elementProperties": {
                    "pageObjectId": page_id,
                    "size": {"height": emu4m, "width": emu4m},
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": 100000,
                        "translateY": 100000,
                        "unit": "EMU",
                    },
                },
            }
        }
    ]

    # Execute the request.
    body = {"requests": requests}
    response = (
        slides_service.presentations()
        .batchUpdate(presentationId=presentation_id, body=body)
        .execute()
    )
    print(f"Added a linked Sheets chart with ID: {presentation_chart_id}")
    return response
  except HttpError as error:
    print(f"An error occurred: {error}")
    return error

```

--------------------------------

### Text Merging in Google Slides Presentation (Python)

Source: https://developers.google.com/workspace/slides/api/guides/merge_hl=ja

This Python snippet shows how to perform text merging in a Google Slides presentation. It reads data from a Google Sheet and uses it to populate placeholders within a template presentation. The function duplicates the template, replaces text, and saves the new presentation, enabling dynamic document generation.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def text_merging(template_presentation_id, data_spreadsheet_id):
  """
  Run Text merging the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member

  try:
    service = build("slides", "v1", credentials=creds)
    sheets_service = build("sheets", "v4", credentials=creds)
    drive_service = build("drive", "v3", credentials=creds)
    # Use the Sheets API to load data, one record per row.
    data_range_notation = "Customers!A2:M6"
    sheets_response = (
        sheets_service.spreadsheets()
        .values()
        .get(spreadsheetId=data_spreadsheet_id, range=data_range_notation)
        .execute()
    )
    values = sheets_response.get("values")

    # For each record, create a new merged presentation.
    for row in values:
      customer_name = row[2]  # name in column 3
      case_description = row[5]  # case description in column 6
      total_portfolio = row[11]  # total portfolio in column 12

      # Duplicate the template presentation using the Drive API.
      copy_title = customer_name + " presentation"
      body = {"name": copy_title}
      drive_response = (
          drive_service.files()
          .copy(fileId=template_presentation_id, body=body)
          .execute()
      )
      presentation_copy_id = drive_response.get("id")

      # Create the text merge (replaceAllText) requests
      # for this presentation.
      requests = [
          {
              "replaceAllText": {
                  "containsText": {
                      "text": "{{customer-name}}",
                      "matchCase": True,
                  },
                  "replaceText": customer_name,
              }
          },
          {
              "replaceAllText": {
                  "containsText": {
                      "text": "{{case-description}}",
                      "matchCase": True,
                  },
                  "replaceText": case_description,
              }
          },
          {
              "replaceAllText": {
                  "containsText": {
                      "text": "{{total-portfolio}}",
                      "matchCase": True,
                  },
                  "replaceText": total_portfolio,
              }
          },
      ]

      # Execute the requests for this presentation.
      body = {"requests": requests}
      response = (
          service.presentations()
          .batchUpdate(presentationId=presentation_copy_id, body=body)
          .execute()
      )

      # Count the total number of replacements made.
      num_replacements = 0
      for reply in response.get("replies"):
        if reply.get("occurrencesChanged") is not None:
          num_replacements += reply.get("replaceAllText").get(
              "occurrencesChanged"
          )
      print(
          "Created presentation for "
          f"{customer_name} with ID: {presentation_copy_id}"
      )
      print(f"Replaced {num_replacements} text instances")

  except HttpError as error:
    print(f"An error occurred: {error}")
    return error


if __name__ == "__main__":
  # Put the template_presentation_id, data_spreadsheet_id
  # of slides

  text_merging(
      "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4",
      "17eqFZl_WK4WVixX8PjvjfLD77DraoFwMDXeiHB3dvuM",
  )

```

--------------------------------

### Create Slide in Python - Google Slides API

Source: https://developers.google.com/workspace/slides/api/guides/create-slide_hl=ja

Creates a new slide in a Google Slides presentation using the Python client library. This snippet outlines the function definition for creating a slide, including necessary imports for authentication and API interaction. It is intended to be a starting point for implementing the slide creation logic.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def create_slide(presentation_id, page_id):
  """
  Creates the Presentation the user has access to.

```

--------------------------------

### Execute Slides API Batch Update to Create Chart (Python)

Source: https://developers.google.com/workspace/slides/api/guides/add-chart_hl=ru

This Python code demonstrates how to execute a batch update request to the Google Slides API to create a linked chart. It constructs the request body with the defined chart creation request and then calls the `batchUpdate` method on the presentations service. The `execute` method sends the request and retrieves the response.

```python
# Execute the request.
body = {"requests": requests}
response = (
    slides_service.presentations()
    .batchUpdate(presentationId=presentation_id, body=body)
    .execute()
)
```

--------------------------------

### Text Merging in Google Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/merge_hl=ar

This Python function demonstrates text merging for Google Slides presentations. It fetches data from a Google Sheet, duplicates a template presentation using the Drive API, and then uses the Slides API to replace placeholder text (e.g., '{{customer-name}}', '{{case-description}}') with the fetched data. It handles potential HTTP errors during API interactions.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def text_merging(template_presentation_id, data_spreadsheet_id):
  """
  Run Text merging the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member

  try:
    service = build("slides", "v1", credentials=creds)
    sheets_service = build("sheets", "v4", credentials=creds)
    drive_service = build("drive", "v3", credentials=creds)
    # Use the Sheets API to load data, one record per row.
    data_range_notation = "Customers!A2:M6"
    sheets_response =
        sheets_service.spreadsheets().values().get(spreadsheetId=data_spreadsheet_id, range=data_range_notation).execute()
    values = sheets_response.get("values")

    # For each record, create a new merged presentation.
    for row in values:
      customer_name = row[2]  # name in column 3
      case_description = row[5]  # case description in column 6
      total_portfolio = row[11]  # total portfolio in column 12

      # Duplicate the template presentation using the Drive API.
      copy_title = customer_name + " presentation"
      body = {"name": copy_title}
      drive_response =
          drive_service.files().copy(fileId=template_presentation_id, body=body).execute()
      presentation_copy_id = drive_response.get("id")

      # Create the text merge (replaceAllText) requests
      # for this presentation.
      requests = [
          {
              "replaceAllText": {
                  "containsText": {
                      "text": "{{customer-name}}",
                      "matchCase": True,
                  },
                  "replaceText": customer_name,
              }
          },
          {
              "replaceAllText": {
                  "containsText": {
                      "text": "{{case-description}}",
                      "matchCase": True,
                  },
                  "replaceText": case_description,
              }
          },
          {
              "replaceAllText": {
                  "containsText": {
                      "text": "{{total-portfolio}}",
                      "matchCase": True,
                  },
                  "replaceText": total_portfolio,
              }
          },
      ]

      # Execute the requests for this presentation.
      body = {"requests": requests}
      response =
          service.presentations().batchUpdate(presentationId=presentation_copy_id, body=body).execute()

      # Count the total number of replacements made.
      num_replacements = 0
      for reply in response.get("replies"):
        if reply.get("occurrencesChanged") is not None:
          num_replacements += reply.get("replaceAllText").get(
              "occurrencesChanged"
          )
      print(
          "Created presentation for "
          f"{customer_name} with ID: {presentation_copy_id}"
      )
      print(f"Replaced {num_replacements} text instances")

  except HttpError as error:
    print(f"An error occurred: {error}")
    return error


if __name__ == "__main__":
  # Put the template_presentation_id, data_spreadsheet_id

```

--------------------------------

### Update Text Style (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=it

Updates the text style of a shape within a Google Slides presentation. This Python snippet demonstrates how to make text bold, italic, colored, and hyperlinked using the Slides API. It handles HTTP errors and executes batch updates.

```python
from googleapiclient.errors import HttpError

def text_style_update(presentation_id, shape_id):
    """Updates text style in a presentation.

    Args:
        presentation_id: The ID of the presentation to update.
        shape_id: The ID of the shape to update.

    Returns:
        The updated presentation.
    """
    requests = [
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 0,
                    "endIndex": 5
                },
                "style": {
                    "bold": True,
                    "italic": True
                },
                "fields": "bold,italic"
            }
        },
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 5,
                    "endIndex": 10
                },
                "style": {
                    "fontFamily": "Times New Roman",
                    "fontSize": {
                        "magnitude": 14,
                        "unit": "PT"
                    },
                    "foregroundColor": {
                        "opaqueColor": {
                            "rgbColor": {
                                "blue": 1.0,
                                "green": 0.0,
                                "red": 0.0
                            }
                        }
                    }
                },
                "fields": "foregroundColor,fontFamily,fontSize"
            }
        },
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 10,
                    "endIndex": 15
                },
                "style": {
                    "link": {
                        "url": "www.example.com"
                    }
                },
                "fields": "link"
            }
        }
    ]

    # Execute the requests.
    body = {"requests": requests}
    response = (
        service.presentations()
        .batchUpdate(presentationId=presentation_id, body=body)
        .execute()
    )
    print(f"Updated the text style for shape with ID:{shape_id}")

    return response
  except HttpError as error:
    print(f"An error occurred: {error}")
    return error


if __name__ == "__main__":
  # Put the presentation_id, shape_id of slides
  # to be submitted.
  text_style_update(
      "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4", "MyTextBox_9"
  )

```

--------------------------------

### Create Slide using Python - Google Slides API

Source: https://developers.google.com/workspace/slides/api/guides/create-slide_hl=tr

Demonstrates how to create a new slide in a Google Slides presentation using Python. It leverages `google.auth` for authentication and `googleapiclient.discovery` to build the Slides API service. The request specifies the slide's object ID, insertion index, and a predefined layout. Includes basic error handling for API calls.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def create_slide(presentation_id, page_id):
  """
  Creates the Presentation the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    service = build("slides", "v1", credentials=creds)
    # Add a slide at index 1 using the predefined
    # 'TITLE_AND_TWO_COLUMNS' layout and the ID page_id.
    requests = [
        {
            "createSlide": {
                "objectId": page_id,
                "insertionIndex": "1",
                "slideLayoutReference": {
                    "predefinedLayout": "TITLE_AND_TWO_COLUMNS"
                },
            }
        }
    ]

    # If you wish to populate the slide with elements,
    # add element create requests here, using the page_id.

    # Execute the request.
    body = {"requests": requests}
    response = (
        service.presentations()
        .batchUpdate(presentationId=presentation_id, body=body)
        .execute()
    )
    create_slide_response = response.get("replies")[0].get("createSlide")
    print(f"Created slide with ID:{(create_slide_response.get('objectId'))}")
  except HttpError as error:
    print(f"An error occurred: {error}")
    print("Slides not created")
    return error

  return response


if __name__ == "__main__":
  # Put the presentation_id, Page_id of slides whose list needs
  # to be submitted.
  create_slide("12SQU9Ik-ShXecJoMtT-LlNwEPiFR7AadnxV2KiBXCnE", "My4ndpage")
```

--------------------------------

### Update Text Style in Google Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=fr

Updates the text style of a shape in a Google Slides presentation. This Python example demonstrates how to bold, italicize, set font color and size, and add hyperlinks to specific ranges of text within a shape. It uses the Google Slides API and handles potential HTTP errors.

```python
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def text_style_update(
    presentation_id: str, shape_id: str
) -> None:
    """Uses the BatchUpdate presentation to update the text style.

    Args:
        presentation_id: The ID of the presentation.
        shape_id: The ID of the shape to update.
    """

    # The ID of the presentation to update.
    # presentation_id = "YOUR_PRESENTATION_ID"

    # The ID of the shape to update.
    # shape_id = "YOUR_SHAPE_ID"

    requests = [
        {
            "update_text_style": {
                "object_id": shape_id,
                "text_range": {
                    "type": "FIXED_RANGE",
                    "startIndex": 0,
                    "endIndex": 5,
                },
                "style": {
                    "bold": True,
                    "italic": True,
                },
                "fields": "bold,italic",
            }
        },
        {
            "update_text_style": {
                "object_id": shape_id,
                "text_range": {
                    "type": "FIXED_RANGE",
                    "startIndex": 5,
                    "endIndex": 10,
                },
                "style": {
                    "font_family": "Times New Roman",
                    "font_size": {
                        "magnitude": 14,
                        "unit": "PT",
                    },
                    "foreground_color": {
                        "opaque_color": {
                            "rgb_color": {
                                "blue": 1.0,
                                "green": 0.0,
                                "red": 0.0,
                            }
                        }
                    },
                },
                "fields": "font_family,font_size,foreground_color",
            }
        },
        {
            "update_text_style": {
                "object_id": shape_id,
                "text_range": {
                    "type": "FIXED_RANGE",
                    "startIndex": 10,
                    "endIndex": 15,
                },
                "style": {
                    "link": {
                        "url": "www.example.com"
                    }
                },
                "fields": "link",
            }
        },
    ]

    # Execute the requests.
    body = {"requests": requests}
    try:
        service = build("slides", "v1")
        response = (
            service.presentations()
            .batchUpdate(presentationId=presentation_id, body=body)
            .execute()
        )
        print(f"Updated the text style for shape with ID:{shape_id}")

        return response
    except HttpError as error:
        print(f"An error occurred: {error}")
        return error


if __name__ == "__main__":
    # Put the presentation_id, shape_id of slides
    # to be submitted.
    text_style_update(
        "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4", "MyTextBox_9"
    )

```

--------------------------------

### Create Presentation - Python

Source: https://developers.google.com/workspace/slides/api/guides/presentations_hl=fa

Creates a Google Slides presentation with a given title using the Google Slides API for Python. It utilizes pre-authorized credentials and the build function from googleapiclient.discovery. The function prints the presentation ID upon successful creation or an error message.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def create_presentation(title):
  """
  Creates the Presentation the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    service = build("slides", "v1", credentials=creds)

    body = {"title": title}
    presentation = service.presentations().create(body=body).execute()
    print(
        f"Created presentation with ID:{(presentation.get('presentationId'))}"
    )
    return presentation

  except HttpError as error:
    print(f"An error occurred: {error}")
    print("presentation not created")
    return error


if __name__ == "__main__":
  # Put the title of the presentation

  create_presentation("finalp")

```

--------------------------------

### Create Textbox with Text in Python

Source: https://developers.google.com/workspace/slides/api/guides/add-shape_hl=fr

This Python snippet demonstrates how to create a textbox and insert text into it using the Google Slides API. It requires the `google-api-python-client` library and involves specifying presentation and page IDs, shape type, size, and text content. Error handling for HTTP requests is included.

```python
from googleapiclient.errors import HttpError

def create_textbox_with_text(presentation_id, page_id):
    # The ID of the presentation to update.
    # presentation_id = "YOUR_PRESENTATION_ID"

    # The ID of the page to update.
    # page_id = "YOUR_PAGE_ID"

    requests = [
        {
            "createShape": {
                "objectId": "MyTextBox_01",
                "shapeType": "TEXT_BOX",
                "elementProperties": {
                    "pageObjectId": page_id,
                    "size": {
                        "height": {
                            "magnitude": 350,
                            "unit": "PT"
                        },
                        "width": {
                            "magnitude": 350,
                            "unit": "PT"
                        }
                    },
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": 350,
                        "translateY": 100,
                        "unit": "PT"
                    }
                }
            }
        },
        {
            "insertText": {
                "objectId": "MyTextBox_01",
                "insertionIndex": 0,
                "text": "New Box Text Inserted!"
            }
        }
    ]

    # See help from the primitive. 
    try:
        body = {"requests": requests}
        response = (
            service.presentations()
            .batchUpdate(presentationId=presentation_id, body=body)
            .execute()
        )
        create_shape_response = response.get("replies")[0].get("createShape")
        print(f"Created textbox with ID:{(create_shape_response.get('objectId'))}")
    except HttpError as error:
        print(f"An error occurred: {error}")

        return error

    return response


if __name__ == "__main__":
  # Put the presentation_id, Page_id of slides whose list needs
  # to be submitted.
  create_textbox_with_text(
      "12SQU9Ik-ShXecJoMtT-LlNwEPiFR7AadnxV2KiBXCnE", "Myfirstpage"
  )

```

--------------------------------

### Replace Text in Google Slides Presentation (Python)

Source: https://developers.google.com/workspace/slides/api/guides/merge_hl=es

This Python snippet shows how to perform text merging in a Google Slides presentation. It fetches data from a Google Sheet, duplicates a template presentation using the Drive API, and then uses the Slides API's batchUpdate method to replace placeholders like '{{customer-name}}', '{{case-description}}', and '{{total-portfolio}}' with actual data. It requires the google-auth, google-api-python-client libraries.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def text_merging(template_presentation_id, data_spreadsheet_id):
  """
  Run Text merging the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member

  try:
    service = build("slides", "v1", credentials=creds)
    sheets_service = build("sheets", "v4", credentials=creds)
    drive_service = build("drive", "v3", credentials=creds)
    # Use the Sheets API to load data, one record per row.
    data_range_notation = "Customers!A2:M6"
    sheets_response = (
        sheets_service.spreadsheets()
        .values()
        .get(spreadsheetId=data_spreadsheet_id, range=data_range_notation)
        .execute()
    )
    values = sheets_response.get("values")

    # For each record, create a new merged presentation.
    for row in values:
      customer_name = row[2]  # name in column 3
      case_description = row[5]  # case description in column 6
      total_portfolio = row[11]  # total portfolio in column 12

      # Duplicate the template presentation using the Drive API.
      copy_title = customer_name + " presentation"
      body = {"name": copy_title}
      drive_response = (
          drive_service.files()
          .copy(fileId=template_presentation_id, body=body)
          .execute()
      )
      presentation_copy_id = drive_response.get("id")

      # Create the text merge (replaceAllText) requests
      # for this presentation.
      requests = [
          {
              "replaceAllText": {
                  "containsText": {
                      "text": "{{customer-name}}",
                      "matchCase": True,
                  },
                  "replaceText": customer_name,
              }
          },
          {
              "replaceAllText": {
                  "containsText": {
                      "text": "{{case-description}}",
                      "matchCase": True,
                  },
                  "replaceText": case_description,
              }
          },
          {
              "replaceAllText": {
                  "containsText": {
                      "text": "{{total-portfolio}}",
                      "matchCase": True,
                  },
                  "replaceText": total_portfolio,
              }
          },
      ]

      # Execute the requests for this presentation.
      body = {"requests": requests}
      response = (
          service.presentations()
          .batchUpdate(presentationId=presentation_copy_id, body=body)
          .execute()
      )

      # Count the total number of replacements made.
      num_replacements = 0
      for reply in response.get("replies"):
        if reply.get("occurrencesChanged") is not None:
          num_replacements += reply.get("replaceAllText").get(
              "occurrencesChanged"
          )
      print(
          "Created presentation for "
          f"{customer_name} with ID: {presentation_copy_id}"
      )
      print(f"Replaced {num_replacements} text instances")

  except HttpError as error:
    print(f"An error occurred: {error}")
    return error


if __name__ == "__main__":

```

--------------------------------

### Create Google Slides Presentation - Python

Source: https://developers.google.com/workspace/slides/api/guides/presentations_hl=ru

This Python snippet demonstrates how to create a new Google Slides presentation using the Google Slides API. It requires authentication credentials and the desired presentation title. The function returns the created presentation object or an HttpError if an issue occurs.

```python
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def create_presentation(title):
  creds, _ = google.auth.default()
  try:
    service = build("slides", "v1", credentials=creds)

    body = {"title": title}
    presentation = service.presentations().create(body=body).execute()
    print(
        f"Created presentation with ID: {(presentation.get('presentationId'))}"
    )
    return presentation

  except HttpError as error:
    print(f"An error occurred: {error}")
    print("presentation not created")
    return error


if __name__ == "__main__":
  # Put the title of the presentation

  create_presentation("finalp")
```

--------------------------------

### Replace text in shape (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=ja

Replaces all text within a specified shape in a Google Slides presentation using the Google API Client Library for Python. This function loads user credentials, builds a Slides API service object, and then executes a batchUpdate request to delete existing text and insert new text.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def simple_text_replace(presentation_id, shape_id, replacement_text):
  """
  Run simple_text_replace the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity

```

--------------------------------

### Authenticate and Build Slides API Service (Python)

Source: https://developers.google.com/workspace/slides/api/quickstart/python_hl=ru

This snippet demonstrates how to authenticate using OAuth 2.0 for installed applications and build a service object to interact with the Google Slides API. It handles loading credentials, running a local server for authorization, saving tokens, and initializing the API client.

```python
flow = InstalledAppFlow.from_client_secrets_file("credentials.json", SCOPES)
creds = flow.run_local_server(port=0)

with open("token.json", "w") as token:
    token.write(creds.to_json())
```

```python
service = build("slides", "v1", credentials=creds)
```

--------------------------------

### Merge Images into Google Slides Presentation (Python)

Source: https://developers.google.com/workspace/slides/api/guides/merge_hl=ja

This Python snippet demonstrates how to merge images into a Google Slides presentation. It duplicates a template presentation using the Drive API, then uses the Slides API's `replaceAllShapesWithImage` method to replace specific placeholder shapes with provided image URLs. The function handles authentication, builds the necessary service objects, constructs the batch update requests, executes them, and finally counts the number of successful replacements. Error handling for API calls is included.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def image_merging(template_presentation_id, image_url, customer_name):
  """image_merging require template_presentation_id,
  image_url and customer_name
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    slides_service = build("slides", "v1", credentials=creds)
    drive_service = build("drive", "v3", credentials=creds)
    logo_url = image_url

    customer_graphic_url = image_url

    # Duplicate the template presentation using the Drive API.
    copy_title = customer_name + " presentation"
    drive_response = (
        drive_service.files()
        .copy(fileId=template_presentation_id, body={"name": copy_title})
        .execute()
    )
    presentation_copy_id = drive_response.get("id")

    # Create the image merge (replaceAllShapesWithImage) requests.
    requests = []
    requests.append(
        {
            "replaceAllShapesWithImage": {
                "imageUrl": logo_url,
                "replaceMethod": "CENTER_INSIDE",
                "containsText": {
                    "text": "{{company-logo}}",
                    "matchCase": True,
                },
            }
        }
    )
    requests.append(
        {
            "replaceAllShapesWithImage": {
                "imageUrl": customer_graphic_url,
                "replaceMethod": "CENTER_INSIDE",
                "containsText": {
                    "text": "{{customer-graphic}}",
                    "matchCase": True,
                },
            }
        }
    )

    # Execute the requests.
    body = {"requests": requests}
    response = (
        slides_service.presentations()
        .batchUpdate(presentationId=presentation_copy_id, body=body)
        .execute()
    )

    # Count the number of replacements made.
    num_replacements = 0

    for reply in response.get("replies"):
      # add below line

      if reply.get("occurrencesChanged") is not None:
        # end tag
        num_replacements += reply.get("replaceAllShapesWithImage").get(
            "occurrencesChanged"
        )

    print(f"Created merged presentation with ID:{presentation_copy_id}")
    print(f"Replaced {num_replacements} shapes with images")
  except HttpError as error:
    print(f"An error occurred: {error}")
    print("Images is not merged")
    return error

  return response


if __name__ == "__main__":
  # Put the template_presentation_id, image_url and customer_name

  image_merging(
      "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4",
      "https://www.google.com/images/branding/" \
      "googlelogo/2x/googlelogo_color_272x92dp.png",
      "Fake Customer",
  )

```

--------------------------------

### Replace Text in Shape (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling

This Python snippet illustrates how to replace text in a Google Slides shape using the Slides API. It defines a function that takes the presentation ID, shape ID, and replacement text as input. The function constructs and executes the necessary batch update requests. Dependencies include the google-api-python-client library.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def simple_text_replace(presentation_id, shape_id, replacement_text):

```

--------------------------------

### Create Textbox with Text - Python

Source: https://developers.google.com/workspace/slides/api/guides/add-shape_hl=ar

This Python script demonstrates creating a textbox and adding text to it via the Google Slides API. It utilizes the 'google-api-python-client' library and requires user authentication. The function takes presentation and page IDs as arguments, returning the API response.

```python
def create_textbox_with_text(presentation_id, page_id):
  """
  Creates the textbox with text, the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    service = build("slides", "v1", credentials=creds)
    # Create a new square textbox, using the supplied element ID.
    element_id = "MyTextBox_10"
    pt350 = {"magnitude": 350, "unit": "PT"}
    requests = [
        {
            "createShape": {
                "objectId": element_id,
                "shapeType": "TEXT_BOX",
                "elementProperties": {
                    "pageObjectId": page_id,
                    "size": {"height": pt350, "width": pt350},
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": 350,
                        "translateY": 100,
                        "unit": "PT",
                    },
                },
            }
        },
        # Insert text into the box, using the supplied element ID.
        {
            "insertText": {
                "objectId": element_id,
                "insertionIndex": 0,
                "text": "New Box Text Inserted!",
            }
        },
    ]

    # Execute the request.

```

--------------------------------

### Get Presentation and Iterate Slides (Python)

Source: https://developers.google.com/workspace/slides/api/quickstart/python_hl=ru

This code retrieves a specific Google Slides presentation by its ID and then iterates through each slide, printing the total number of slides. It requires a pre-built `service` object and a `PRESENTATION_ID`.

```python
presentation = service.presentations().get(presentationId=PRESENTATION_ID).execute()
slides = presentation.get("slides")

print(f"The presentation contains {len(slides)} slides:")
for i, slide in enumerate(slides):
    print(

```

--------------------------------

### Embed Linked Google Sheets Chart in Python

Source: https://developers.google.com/workspace/slides/api/guides/add-chart_hl=hi

Embeds a Google Sheets chart into a Google Slides presentation using the Google Slides API in Python. The chart can be linked to the Google Sheet, allowing it to be refreshed if the Sheet is updated. Requires `google-api-python-client` and `google-auth-httplib2` libraries.

```python
from googleapiclient.errors import HttpError

def create_sheets_chart(presentation_id, page_id, spreadsheet_id, sheet_chart_id):
    # The ID of the presentation to update.
    # presentation_id = "YOUR_PRESENTATION_ID"

    # The ID of the page to which the chart will be added.
    # page_id = "YOUR_PAGE_ID"

    # The ID of the spreadsheet containing the chart.
    # spreadsheet_id = "YOUR_SPREADSHEET_ID"

    # The ID of the chart in the spreadsheet.
    # sheet_chart_id = "YOUR_SHEET_CHART_ID"

    try:
        slides_service = build("slides", "v1", credentials=creds)

        # A Google Sheets chart can be embedded into a presentation.
        # The chart is embedded with object ID "PRESENTATION_CHART_ID".
        requests = [
            {
                "createSheetsChart": {
                    "objectId": sheet_chart_id,
                    "spreadsheetId": spreadsheet_id,
                    "chartId": int(sheet_chart_id), # Ensure chartId is an integer
                    "linkingMode": "LINKED",
                    "elementProperties": {
                        "pageObjectId": page_id,
                        "size": {
                            "height": {
                                "magnitude": 4000000,
                                "unit": "EMU"
                            },
                            "width": {
                                "magnitude": 4000000,
                                "unit": "EMU"
                            }
                        },
                        "transform": {
                            "scaleX": 1,
                            "scaleY": 1,
                            "translateX": 100000,
                            "translateY": 100000,
                            "unit": "EMU"
                        },
                    },
                }
            }
        ]

        # Execute the request.
        body = {"requests": requests}
        response = (
            slides_service.presentations()
            .batchUpdate(presentationId=presentation_id, body=body)
            .execute()
        )
        print(f"Added a linked Sheets chart with ID: {presentation_chart_id}")
        return response
    except HttpError as error:
        print(f"An error occurred: {error}")
        return error


if __name__ == "__main__":
  # Put the presentation_id, Page_id of slides
  # spreadsheet_id and sheet_chart_id to be submitted.
  create_sheets_chart(
      "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4",
      "FIRSTSLIDE",
      "17eqFZl_WK4WVixX8PjvjfLD77DraoFwMDXeiHB3dvuM",
      "1107320627",
  )

```

--------------------------------

### Create Textbox with Text - Python

Source: https://developers.google.com/workspace/slides/api/guides/add-shape_hl=bn

This Python snippet demonstrates creating a textbox with text on a Google Slides presentation. It uses the `google-api-python-client` library to authenticate and build the Slides API service. The code constructs a list of requests to create the shape and insert text, then executes them via a batch update.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def create_textbox_with_text(presentation_id, page_id):
  """
  Creates the textbox with text, the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    service = build("slides", "v1", credentials=creds)
    # Create a new square textbox, using the supplied element ID.
    element_id = "MyTextBox_10"
    pt350 = {"magnitude": 350, "unit": "PT"}
    requests = [
        {
            "createShape": {
                "objectId": element_id,
                "shapeType": "TEXT_BOX",
                "elementProperties": {
                    "pageObjectId": page_id,
                    "size": {"height": pt350, "width": pt350},
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": 350,
                        "translateY": 100,
                        "unit": "PT",
                    },
                },
            }
        },
        # Insert text into the box, using the supplied element ID.
        {
            "insertText": {
                "objectId": element_id,
                "insertionIndex": 0,
                "text": "New Box Text Inserted!",
            }
        },
    ]

    # Execute the requests.
    body = {"requests": requests}
    response = service.presentations().batchUpdate(presentationId=presentation_id, body=body).execute()
    print(f"Created textbox with ID: {response.get('replies')[0].get('createShape').get('objectId')}")
    return response
  except HttpError as error:
    print(f"An error occurred: {error}")
    return None

```

--------------------------------

### Python - Create Textbox

Source: https://developers.google.com/workspace/slides/api/guides/add-shape_hl=fr

This Python snippet shows how to create a textbox and insert text into it using the Google Slides API.

```APIDOC
## POST /v1/presentations/{presentationId}:batchUpdate

### Description
Creates a new textbox and inserts text into it within a Google Slides presentation.

### Method
POST

### Endpoint
/v1/presentations/{presentationId}:batchUpdate

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to update.

#### Query Parameters
None

#### Request Body
- **requests** (array) - Required - A list of requests to perform on the presentation.
  - **createShape** (object) - Defines the properties of the shape to create.
    - **object_id_prop** (string) - Required - The ID of the object to create.
    - **shape_type** (string) - Required - The type of shape to create (e.g., "TEXT_BOX").
    - **element_properties** (object) - Properties of the element.
      - **page_object_id** (string) - Required - The ID of the page where the object will be created.
      - **size** (object) - The size of the object.
        - **height** (object) - The height of the object.
          - **magnitude** (number) - Required - The magnitude of the height.
          - **unit** (string) - Required - The unit of the height (e.g., "PT").
        - **width** (object) - The width of the object.
          - **magnitude** (number) - Required - The magnitude of the width.
          - **unit** (string) - Required - The unit of the width (e.g., "PT").
      - **transform** (object) - The transformation to apply to the object.
        - **scale_x** (number) - Required - The X-axis scale.
        - **scale_y** (number) - Required - The Y-axis scale.
        - **translate_x** (number) - Required - The X-axis translation.
        - **translate_y** (number) - Required - The Y-axis translation.
        - **unit** (string) - Required - The unit of the transformation (e.g., "PT").
  - **insertText** (object) - Defines the text to insert into the shape.
    - **object_id_prop** (string) - Required - The ID of the object to insert text into.
    - **insertion_index** (integer) - Required - The index at which to insert the text.
    - **text** (string) - Required - The text to insert.

### Request Example
```json
{
  "requests": [
    {
      "createShape": {
        "objectId": "MyTextBox_01",
        "shapeType": "TEXT_BOX",
        "elementProperties": {
          "pageObjectId": "Myfirstpage",
          "size": {
            "height": {
              "magnitude": 350,
              "unit": "PT"
            },
            "width": {
              "magnitude": 350,
              "unit": "PT"
            }
          },
          "transform": {
            "scaleX": 1,
            "scaleY": 1,
            "translateX": 350,
            "translateY": 100,
            "unit": "PT"
          }
        }
      }
    },
    {
      "insertText": {
        "objectId": "MyTextBox_01",
        "insertionIndex": 0,
        "text": "New Box Text Inserted!"
      }
    }
  ]
}
```

### Response
#### Success Response (200)
- **replies** (array) - A list of replies corresponding to the requests made.
  - **createShape** (object) - Information about the created shape.
    - **objectId** (string) - The ID of the created object.

#### Response Example
```json
{
  "replies": [
    {
      "createShape": {
        "objectId": "MyTextBox_01"
      }
    }
  ]
}
```
```

--------------------------------

### Create Textbox with Text - Python

Source: https://developers.google.com/workspace/slides/api/guides/add-shape_hl=th

This Python snippet shows how to create a textbox with specified text on a Google Slides presentation. It utilizes the Google Slides API's batchUpdate method to send a list of requests. Dependencies include the google-api-python-client library.

```python
from googleapiclient.errors import HttpError

def create_textbox_with_text(presentation_id, page_id):
    """Creates a textbox with text on a presentation.

    Args:
        presentation_id: The ID of the presentation to update.
        page_id: The ID of the page to add the textbox to.

    Returns:
        The API response.
    """
    # The ID of the textbox to be created.
    element_id = 'MyTextBox_01'

    requests = [
        {
            "createShape": {
                "objectId": element_id,
                "shapeType": "TEXT_BOX",
                "elementProperties": {
                    "pageObjectId": page_id,
                    "size": {
                        "width": {
                            "magnitude": 350,
                            "unit": "PT"
                        },
                        "height": {
                            "magnitude": 350,
                            "unit": "PT"
                        }
                    },
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": 350,
                        "translateY": 100,
                        "unit": "PT"
                    }
                }
            }
        },
        {
            "insertText": {
                "objectId": element_id,
                "insertionIndex": 0,
                "text": "New Box Text Inserted!"
            }
        }
    ]

    # Execute the request.
    body = {"requests": requests}
    try:
        response = (
            service.presentations()
            .batchUpdate(presentationId=presentation_id, body=body)
            .execute()
        )
        create_shape_response = response.get("replies")[0].get("createShape")
        print(f"Created textbox with ID:{(create_shape_response.get('objectId'))}")
    except HttpError as error:
        print(f"An error occurred: {error}")
        return error

    return response


if __name__ == "__main__":
    # Put the presentation_id, Page_id of slides whose list needs
    # to be submitted.
    create_textbox_with_text(
        "12SQU9Ik-ShXecJoMtT-LlNwEPiFR7AadnxV2KiBXCnE", "Myfirstpage"
    )
```

--------------------------------

### Text Merging in Google Slides - Python

Source: https://developers.google.com/workspace/slides/api/guides/merge_hl=id

This Python snippet shows how to perform text merging in Google Slides using the Slides, Sheets, and Drive APIs. It reads data from a specified spreadsheet range and uses it to populate placeholders in a copied presentation template. It requires Google Cloud authentication.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def text_merging(template_presentation_id, data_spreadsheet_id):
  """
  Run Text merging the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member

  try:
    service = build("slides", "v1", credentials=creds)
    sheets_service = build("sheets", "v4", credentials=creds)
    drive_service = build("drive", "v3", credentials=creds)
    # Use the Sheets API to load data, one record per row.
    data_range_notation = "Customers!A2:M6"
    sheets_response = (
        sheets_service.spreadsheets()
        .values()
        .get(spreadsheetId=data_spreadsheet_id, range=data_range_notation)
        .execute()
    )
    values = sheets_response.get("values")

    # For each record, create a new merged presentation.
    for row in values:
      customer_name = row[2]  # name in column 3
      case_description = row[5]  # case description in column 6
      total_portfolio = row[11]  # total portfolio in column 12

      # Duplicate the template presentation using the Drive API.
      copy_title = customer_name + " presentation"
      body = {"name": copy_title}
      drive_response = (
          drive_service.files()
          .copy(fileId=template_presentation_id, body=body)
          .execute()
      )
      presentation_copy_id = drive_response.get("id")

      # Create the text merge (replaceAllText) requests
      # for this presentation.
      requests = [
          {
              "replaceAllText": {
                  "containsText": {
                      "text": "{{customer-name}}",
                      "matchCase": True,
                  },
                  "replaceText": customer_name,
              }
          },
          {
              "replaceAllText": {
                  "containsText": {
                      "text": "{{case-description}}",
                      "matchCase": True,
                  },
                  "replaceText": case_description,
              }
          },
          {
              "replaceAllText": {
                  "containsText": {
                      "text": "{{total-portfolio}}",
                      "matchCase": True,
                  },
                  "replaceText": total_portfolio,
              }
          },
      ]

      # Execute the requests for this presentation.
      body = {"requests": requests}
      response = (
          service.presentations()
          .batchUpdate(presentationId=presentation_copy_id, body=body)
          .execute()
      )

      # Count the total number of replacements made.
      num_replacements = 0
      for reply in response.get("replies"):
        if reply.get("occurrencesChanged") is not None:
          num_replacements += reply.get("replaceAllText").get(
              "occurrencesChanged"
          )
      print(
          "Created presentation for "
          f"{customer_name} with ID: {presentation_copy_id}"
      )
      print(f"Replaced {num_replacements} text instances")

  except HttpError as error:
    print(f"An error occurred: {error}")
    return error


if __name__ == "__main__":
  # Put the template_presentation_id, data_spreadsheet_id

```

--------------------------------

### Execute Main Function for Slides API in Python

Source: https://developers.google.com/workspace/slides/api/guides/add-chart

This Python snippet shows the standard 'if __name__ == "__main__":' block to execute a specific function when the script is run directly. It calls the 'refresh_sheets_chart' function with a presentation ID and chart ID. Ensure the 'refresh_sheets_chart' function is defined elsewhere.

```python
if __name__ == "__main__":
  # Put the presentation_id, presentation_chart_id
  # to be submitted.
  refresh_sheets_chart(
      "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4", "1107320627"
  )
```

--------------------------------

### Replace Text in Google Slides Presentation (Python)

Source: https://developers.google.com/workspace/slides/api/guides/merge_hl=hi

This Python snippet demonstrates text merging in Google Slides using the Google API client library. It fetches data from a Google Sheet, duplicates a template presentation using the Drive API, and then uses the Slides API to replace placeholder text (e.g., '{{customer-name}}', '{{case-description}}', '{{total-portfolio}}') with the fetched data. The code iterates through each row of data, creates a new presentation copy, applies the replacements, and prints the success message along with the number of text instances changed. It requires authentication credentials and the necessary Google API service builds.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def text_merging(template_presentation_id, data_spreadsheet_id):
  """
  Run Text merging the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member

  try:
    service = build("slides", "v1", credentials=creds)
    sheets_service = build("sheets", "v4", credentials=creds)
    drive_service = build("drive", "v3", credentials=creds)
    # Use the Sheets API to load data, one record per row.
    data_range_notation = "Customers!A2:M6"
    sheets_response =
        sheets_service.spreadsheets()
        .values()
        .get(spreadsheetId=data_spreadsheet_id, range=data_range_notation)
        .execute()
    values = sheets_response.get("values")

    # For each record, create a new merged presentation.
    for row in values:
      customer_name = row[2]  # name in column 3
      case_description = row[5]  # case description in column 6
      total_portfolio = row[11]  # total portfolio in column 12

      # Duplicate the template presentation using the Drive API.
      copy_title = customer_name + " presentation"
      body = {"name": copy_title}
      drive_response =
          drive_service.files()
          .copy(fileId=template_presentation_id, body=body)
          .execute()
      presentation_copy_id = drive_response.get("id")

      # Create the text merge (replaceAllText) requests
      # for this presentation.
      requests = [
          {
              "replaceAllText": {
                  "containsText": {
                      "text": "{{customer-name}}",
                      "matchCase": True,
                  },
                  "replaceText": customer_name,
              }
          },
          {
              "replaceAllText": {
                  "containsText": {
                      "text": "{{case-description}}",
                      "matchCase": True,
                  },
                  "replaceText": case_description,
              }
          },
          {
              "replaceAllText": {
                  "containsText": {
                      "text": "{{total-portfolio}}",
                      "matchCase": True,
                  },
                  "replaceText": total_portfolio,
              }
          },
      ]

      # Execute the requests for this presentation.
      body = {"requests": requests}
      response =
          service.presentations()
          .batchUpdate(presentationId=presentation_copy_id, body=body)
          .execute()

      # Count the total number of replacements made.
      num_replacements = 0
      for reply in response.get("replies"):
        if reply.get("occurrencesChanged") is not None:
          num_replacements += reply.get("replaceAllText").get(
              "occurrencesChanged"
          )
      print(
          "Created presentation for "
          f"{customer_name} with ID: {presentation_copy_id}"
      )
      print(f"Replaced {num_replacements} text instances")

  except HttpError as error:
    print(f"An error occurred: {error}")
    return error


if __name__ == "__main__":

```

--------------------------------

### Update text style in Python

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=zh-cn

Updates the text style of a specified range within a shape in a Google Slides presentation using the Python client library. It allows for applying bold, italic, font family, size, color, and hyperlink formatting. Requires the Google Slides API and appropriate authentication.

```python
requests = [
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 0,
                    "endIndex": 5,
                },
                "style": {"bold": True, "italic": True},
                "fields": "bold,italic",
            }
        },
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 5,
                    "endIndex": 10,
                },
                "style": {
                    "fontFamily": "Times New Roman",
                    "fontSize": {"magnitude": 14, "unit": "PT"},
                    "foregroundColor": {
                        "opaqueColor": {
                            "rgbColor": {
                                "blue": 1.0,
                                "green": 0.0,
                                "red": 0.0,
                            }
                        }
                    },
                },
                "fields": "foregroundColor,fontFamily,fontSize",
            }
        },
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 10,
                    "endIndex": 15,
                },
                "style": {"link": {"url": "www.example.com"}},
                "fields": "link",
            }
        },
    ]

    # Execute the requests.
    body = {"requests": requests}
    response = (
        service.presentations()
        .batchUpdate(presentationId=presentation_id, body=body)
        .execute()
    )
    print(f"Updated the text style for shape with ID:{shape_id}")

    return response
  except HttpError as error:
    print(f"An error occurred: {error}")
    return error
```

--------------------------------

### Replace Text in Google Slides Presentation

Source: https://developers.google.com/workspace/slides/api/guides/merge

This Python code snippet demonstrates how to construct and execute a batchUpdate request for the Google Slides API. It defines requests to replace specific text occurrences within a presentation, then executes these updates and counts the total number of replacements.

```python
requests = [
    {
        "replaceAllText": {
            "containsText": {
                "text": "{{case-description}}",
                "matchCase": True
            },
            "replaceText": case_description
        }
    },
    {
        "replaceAllText": {
            "containsText": {
                "text": "{{total-portfolio}}",
                "matchCase": True
            },
            "replaceText": total_portfolio
        }
    }
]

# Execute the requests for this presentation.
body = {"requests": requests}
response = (
    service.presentations()
    .batchUpdate(presentationId=presentation_copy_id, body=body)
    .execute()
)

# Count the total number of replacements made.
num_replacements = 0
for reply in response.get("replies"):
  if reply.get("occurrencesChanged") is not None:
    num_replacements += reply.get("replaceAllText").get("occurrencesChanged")

```

--------------------------------

### Duplicate Presentation and Replace Text using Google Slides API (Python)

Source: https://developers.google.com/workspace/slides/api/guides/merge

This snippet demonstrates how to duplicate a presentation using the Drive API and then perform text replacements within the duplicated presentation using the Slides API. It iterates through rows of data, extracts relevant information, and uses it to name the new presentation and update placeholder text. Dependencies include the Google API client libraries for Drive and Slides.

```python
for row in values:
  customer_name = row[2]  # name in column 3
  case_description = row[5]  # case description in column 6
  total_portfolio = row[11]  # total portfolio in column 12

  # Duplicate the template presentation using the Drive API.
  copy_title = customer_name + " presentation"
  body = {"name": copy_title}
  drive_response = (
      drive_service.files()
      .copy(fileId=template_presentation_id, body=body)
      .execute()
  )
  presentation_copy_id = drive_response.get("id")

  # Create the text merge (replaceAllText) requests
  # for this presentation.
  requests = [
      {
          "replaceAllText": {
              "containsText": {
                  "text": "{{customer-name}}",
                  "matchCase": True,
              },
              "replaceText": customer_name,
          }
      },
      {
          "replaceAllText": {
              "containsText": {

```

--------------------------------

### Authenticate and Get Presentation Slides (Python)

Source: https://developers.google.com/workspace/slides/api/quickstart/python

This snippet handles authentication for the Google Slides API using OAuth 2.0. It checks for existing credentials, refreshes them if expired, or initiates an authorization flow. It then builds the Slides API service and retrieves the number of slides in a given presentation. Requires `google-api-python-client` and `google-auth-oauthlib`.

```python
try:
    service = build("slides", "v1", credentials=creds)

    # Call the Slides API
    presentation = (
        service.presentations()
        .get(presentationId=PRESENTATION_ID)
        .execute()
    )
    slides = presentation.get("slides")

    print(f"The presentation contains {len(slides)} slides:")
except Exception as e:
    print(f"An error occurred: {e}")
```

--------------------------------

### Update text style - Python

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=fa

This Python snippet demonstrates how to update the text style of a shape in a Google Slides presentation. It utilizes the Google Slides API to apply bold, italic, font family, font size, and hyperlink formatting to specified text ranges. It requires the google-api-python-client library and authenticates using default credentials.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def text_style_update(presentation_id, shape_id):
  """
  create_sheets_chart the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    service = build("slides", "v1", credentials=creds)
    # Update the text style so that the first 5 characters are bolded
    # and italicized, the next 5 are displayed in blue 14 pt Times
    # New Roman font, and the next 5 are hyperlinked.
    requests = [
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 0,
                    "endIndex": 5,
                },
                "style": {"bold": True, "italic": True},
                "fields": "bold,italic",
            }
        },
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 5,
                    "endIndex": 10,
                },
                "style": {
                    "fontFamily": "Times New Roman",
                    "fontSize": {"magnitude": 14, "unit": "PT"},
                    "foregroundColor": {
                        "opaqueColor": {
                            "rgbColor": {
                                "blue": 1.0,
                                "green": 0.0,
                                "red": 0.0,
                            }
                        }
                    },
                },
                "fields": "foregroundColor,fontFamily,fontSize",
            }
        },
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 10,
                    "endIndex": 15,
                },
                "style": {"link": {"url": "www.example.com"}},
                "fields": "link",
            }
        },
    ]

    # Execute the requests.
    batch_update_response = service.presentations().batchUpdate(
        presentationId=presentation_id, body={"requests": requests}
    ).execute()
    return batch_update_response
  except HttpError as error:
    print(f"An API error occurred: {error.resp.status} {error.content}")
    return None
```
```

--------------------------------

### Copy Presentation using Python - Google Slides API

Source: https://developers.google.com/workspace/slides/api/guides/presentations

Copies a Google Slides presentation using the Google Drive API. This function takes the presentation ID and a body object for the new presentation, then returns the ID of the copied presentation. It includes error handling for `HttpError`.

```Python
drive_service.files().copy(fileId=presentation_id, body=body).execute()
  )
  presentation_copy_id = drive_response.get("id")
except HttpError as error:
  print(f"An error occurred: {error}")
  print("Presentations  not copied")
  return error

return presentation_copy_id
```

--------------------------------

### Execute Slides API Requests

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=ru

This Python code demonstrates how to execute a batch of requests against the Google Slides API. It constructs the request body with a list of operations and sends it using the provided service object. The `service` object must be an authenticated Google Slides API service client.

```Python
# Execute the requests.
body = {"requests": requests}
response = (
    service.presentations()

```

--------------------------------

### Create Textbox with Text in Python

Source: https://developers.google.com/workspace/slides/api/guides/add-shape_hl=it

This Python snippet utilizes the Google Slides API to create a new textbox on a specified slide within a presentation. It defines the shape, size, and position of the textbox, then inserts text into it. Error handling for HTTP requests is included.

```python
from googleapiclient.errors import HttpError

def create_textbox_with_text(presentation_id, page_id):
    # Define the shape, size, and position of the textbox.
    requests = [
        {
            "createShape": {
                "objectId": "MyTextBox_01",
                "shapeType": "TEXT_BOX",
                "elementProperties": {
                    "pageObjectId": page_id,
                    "size": {
                        "height": {
                            "magnitude": 350,
                            "unit": "PT"
                        },
                        "width": {
                            "magnitude": 350,
                            "unit": "PT"
                        }
                    },
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": 350,
                        "translateY": 100,
                        "unit": "PT"
                    }
                }
            }
        },
        # Insert text into the box.
        {
            "insertText": {
                "objectId": "MyTextBox_01",
                "insertionIndex": 0,
                "text": "New Box Text Inserted!"
            }
        },
    ]

    # Execute the request.
    body = {"requests": requests}
    try:
        response = (
            service.presentations()
            .batchUpdate(presentationId=presentation_id, body=body)
            .execute()
        )
        create_shape_response = response.get("replies")[0].get("createShape")
        print(f"Created textbox with ID:{(create_shape_response.get('objectId'))}")
    except HttpError as error:
        print(f"An error occurred: {error}")

    return response


if __name__ == "__main__":
  # Put the presentation_id, Page_id of slides whose list needs
  # to be submitted.
  create_textbox_with_text(
      "12SQU9Ik-ShXecJoMtT-LlNwEPiFR7AadnxV2KiBXCnE", "Myfirstpage"
  )

```

--------------------------------

### Python: Replace Text in Google Slides Presentation

Source: https://developers.google.com/workspace/slides/api/guides/merge_hl=it

This Python code snippet shows how to perform text merging in a Google Slides presentation. It fetches data from a Google Sheet and uses it to replace placeholders in a presentation template. The function duplicates the template, then uses the Slides API's batchUpdate method to substitute text like '{{customer-name}}', '{{case-description}}', and '{{total-portfolio}}' with actual data from the spreadsheet.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def text_merging(template_presentation_id, data_spreadsheet_id):
  """
  Run Text merging the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member

  try:
    service = build("slides", "v1", credentials=creds)
    sheets_service = build("sheets", "v4", credentials=creds)
    drive_service = build("drive", "v3", credentials=creds)
    # Use the Sheets API to load data, one record per row.
    data_range_notation = "Customers!A2:M6"
    sheets_response = (
        sheets_service.spreadsheets()
        .values()
        .get(spreadsheetId=data_spreadsheet_id, range=data_range_notation)
        .execute()
    )
    values = sheets_response.get("values")

    # For each record, create a new merged presentation.
    for row in values:
      customer_name = row[2]  # name in column 3
      case_description = row[5]  # case description in column 6
      total_portfolio = row[11]  # total portfolio in column 12

      # Duplicate the template presentation using the Drive API.
      copy_title = customer_name + " presentation"
      body = {"name": copy_title}
      drive_response = (
          drive_service.files()
          .copy(fileId=template_presentation_id, body=body)
          .execute()
      )
      presentation_copy_id = drive_response.get("id")

      # Create the text merge (replaceAllText) requests
      # for this presentation.
      requests = [
          {
              "replaceAllText": {
                  "containsText": {
                      "text": "{{customer-name}}",
                      "matchCase": True,
                  },
                  "replaceText": customer_name,
              }
          },
          {
              "replaceAllText": {
                  "containsText": {
                      "text": "{{case-description}}",
                      "matchCase": True,
                  },
                  "replaceText": case_description,
              }
          },
          {
              "replaceAllText": {
                  "containsText": {
                      "text": "{{total-portfolio}}",
                      "matchCase": True,
                  },
                  "replaceText": total_portfolio,
              }
          },
      ]

      # Execute the requests for this presentation.
      body = {"requests": requests}
      response = (
          service.presentations()
          .batchUpdate(presentationId=presentation_copy_id, body=body)
          .execute()
      )

      # Count the total number of replacements made.
      num_replacements = 0
      for reply in response.get("replies"):
        if reply.get("occurrencesChanged") is not None:
          num_replacements += reply.get("replaceAllText").get(
              "occurrencesChanged"
          )
      print(
          "Created presentation for "
          f"{customer_name} with ID: {presentation_copy_id}"
      )
      print(f"Replaced {num_replacements} text instances")

  except HttpError as error:
    print(f"An error occurred: {error}")
    return error


if __name__ == "__main__":

```

--------------------------------

### Update Text Style for Shape (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=es

This Python snippet updates the text style of a shape within a Google Slides presentation. It demonstrates how to apply bold, italic, font size, color, and hyperlink formatting to specific ranges of text. Requires the Google API client library.

```Python
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def text_style_update(presentation_id, shape_id):
    # Define the requests to update the text style.
    requests = [
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 0,
                    "endIndex": 5
                },
                "style": {
                    "bold": True,
                    "italic": True
                },
                "fields": "bold,italic"
            }
        },
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 5,
                    "endIndex": 10
                },
                "style": {
                    "fontFamily": "Times New Roman",
                    "fontSize": {
                        "magnitude": 14,
                        "unit": "PT"
                    },
                    "foregroundColor": {
                        "opaqueColor": {
                            "rgbColor": {
                                "blue": 1.0,
                                "green": 0.0,
                                "red": 0.0
                            }
                        }
                    }
                },
                "fields": "foregroundColor,fontFamily,fontSize"
            }
        },
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 10,
                    "endIndex": 15
                },
                "style": {
                    "link": {
                        "url": "www.example.com"
                    }
                },
                "fields": "link"
            }
        },
    ]

    # Execute the requests.
    body = {"requests": requests}
    try:
        response = (
            service.presentations()
            .batchUpdate(presentationId=presentation_id, body=body)
            .execute()
        )
        print(f"Updated the text style for shape with ID:{shape_id}")
        return response
    except HttpError as error:
        print(f"An error occurred: {error}")
        return error


if __name__ == "__main__":
  # Put the presentation_id, shape_id of slides
  # to be submitted.
  text_style_update(
      "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4", "MyTextBox_9"
  )

```

--------------------------------

### Update Text Style - Python

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=de

This Python code snippet updates the text style for a specified shape within a Google Slides presentation. It demonstrates making text bold, italic, changing font properties like family and size, setting text color, and applying hyperlinks to specific text ranges. It utilizes the google-api-python-client library and requires user authentication.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def text_style_update(presentation_id, shape_id):
  """
  create_sheets_chart the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    service = build("slides", "v1", credentials=creds)
    # Update the text style so that the first 5 characters are bolded
    # and italicized, the next 5 are displayed in blue 14 pt Times
    # New Roman font, and the next 5 are hyperlinked.
    requests = [
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 0,
                    "endIndex": 5,
                },
                "style": {"bold": True, "italic": True},
                "fields": "bold,italic",
            }
        },
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 5,
                    "endIndex": 10,
                },
                "style": {
                    "fontFamily": "Times New Roman",
                    "fontSize": {"magnitude": 14, "unit": "PT"},
                    "foregroundColor": {
                        "opaqueColor": {
                            "rgbColor": {
                                "blue": 1.0,
                                "green": 0.0,
                                "red": 0.0,
                            }
                        }
                    },
                },
                "fields": "foregroundColor,fontFamily,fontSize",
            }
        },
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 10,
                    "endIndex": 15,
                },
                "style": {"link": {"url": "www.example.com"}},
                "fields": "link",
            }
        },
    ]

    # Execute the requests.
    body = {"requests": requests}
    response = (
        service.presentations()
        .batchUpdate(presentationId=presentation_id, body=body)
        .execute()
    )
    return response
  except HttpError as error:
    print(f"An error occurred: {error}")
    return error

```

--------------------------------

### Create Bulleted Text (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=hi

Adds arrow-diamond-disc bullets to all text within a specified shape in a Google Slides presentation using Python.

```APIDOC
## Create Bulleted Text (Python)

### Description
Adds bullet points to text in a shape using the Slides API with Python.

### Method
`slides_service.presentations().batchUpdate().execute()`

### Endpoint
`https://slides.googleapis.com/v1/presentations/{presentationId}:batchUpdate`

### Parameters
#### Path Parameters
- **presentation_id** (string) - Required - The ID of the presentation.
- **shape_id** (string) - Required - The ID of the shape to add bullets to.

#### Request Body
```json
{
  "requests": [
    {
      "createParagraphBullets": {
        "objectId": "shape_id",
        "textRange": {
          "type": "ALL"
        },
        "bulletPreset": "BULLET_ARROW_DIAMOND_DISC"
      }
    }
  ]
}
```

### Request Example
```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def create_bulleted_text(presentation_id, shape_id):
  creds, _ = google.auth.default()
  try:
    slides_service = build("slides", "v1", credentials=creds)
    requests = [
        {
            "createParagraphBullets": {
                "objectId": shape_id,
                "textRange": {"type": "ALL"},
                "bulletPreset": "BULLET_ARROW_DIAMOND_DISC",
            }
        }
    ]

    body = {"requests": requests}
    response = (
        slides_service.presentations()
        .batchUpdate(presentationId=presentation_id, body=body)
        .execute()
    )
    print(f"Added bullets to text in shape with ID: {shape_id}")

    return response
  except HttpError as error:
    print(f"An error occurred: {error}")
    return error
```

### Response
#### Success Response (200)
Returns a `BatchUpdatePresentationResponse` object.

#### Response Example
```json
{
  "//": "Response contains a list of reply objects corresponding to the requests."
}
```
```

--------------------------------

### Create Presentation using Python - Google Slides API

Source: https://developers.google.com/workspace/slides/api/guides/presentations_hl=ru

This Python function creates a new Google Slides presentation. It relies on google-auth and googleapiclient libraries for authentication and API interaction. The function accepts a presentation title and handles potential HTTP errors, providing guidance on setting up OAuth2 credentials.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def create_presentation(title):
  """
  Creates the Presentation the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
```

--------------------------------

### Copy Presentation in Google Slides API (Python)

Source: https://developers.google.com/workspace/slides/api/guides/presentations_hl=ru

This Python snippet demonstrates how to copy a presentation using the Google Slides API. It utilizes the Drive API service to perform the copy operation. The function takes the presentation ID and a body object as input, and returns the ID of the copied presentation. It includes error handling for HttpError.

```python
drive_service.files().copy(fileId=presentation_id, body=body).execute()
 presentation_copy_id = drive_response.get("id")
except HttpError as error:
 print(f"An error occurred: {error}")
 print("Presentations  not copied")
 return error

return presentation_copy_id
```

--------------------------------

### Merge images into Google Slides presentation (Python)

Source: https://developers.google.com/workspace/slides/api/guides/merge_hl=es

This Python snippet demonstrates merging images into a Google Slides presentation. It utilizes the Drive API to copy a template presentation and the Slides API to perform image replacements with `replaceAllShapesWithImage`. The function takes a template presentation ID, image URL, and customer name as input, and prints the ID of the new presentation and the number of replacements made. Error handling for HTTP requests is included.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def image_merging(template_presentation_id, image_url, customer_name):
  """image_merging require template_presentation_id,
  image_url and customer_name
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    slides_service = build("slides", "v1", credentials=creds)
    drive_service = build("drive", "v3", credentials=creds)
    logo_url = image_url

    customer_graphic_url = image_url

    # Duplicate the template presentation using the Drive API.
    copy_title = customer_name + " presentation"
    drive_response = (
        drive_service.files()
        .copy(fileId=template_presentation_id, body={"name": copy_title})
        .execute()
    )
    presentation_copy_id = drive_response.get("id")

    # Create the image merge (replaceAllShapesWithImage) requests.
    requests = []
    requests.append(
        {
            "replaceAllShapesWithImage": {
                "imageUrl": logo_url,
                "replaceMethod": "CENTER_INSIDE",
                "containsText": {
                    "text": "{{company-logo}}",
                    "matchCase": True,
                },
            }
        }
    )
    requests.append(
        {
            "replaceAllShapesWithImage": {
                "imageUrl": customer_graphic_url,
                "replaceMethod": "CENTER_INSIDE",
                "containsText": {
                    "text": "{{customer-graphic}}",
                    "matchCase": True,
                },
            }
        }
    )

    # Execute the requests.
    body = {"requests": requests}
    response = (
        slides_service.presentations()
        .batchUpdate(presentationId=presentation_copy_id, body=body)
        .execute()
    )

    # Count the number of replacements made.
    num_replacements = 0

    for reply in response.get("replies"):
      # add below line

      if reply.get("occurrencesChanged") is not None:
        # end tag
        num_replacements += reply.get("replaceAllShapesWithImage").get(
            "occurrencesChanged"
        )

    print(f"Created merged presentation with ID:{presentation_copy_id}")
    print(f"Replaced {num_replacements} shapes with images")
  except HttpError as error:
    print(f"An error occurred: {error}")
    print("Images is not merged")
    return error

  return response


if __name__ == "__main__":
  # Put the template_presentation_id, image_url and customer_name

  image_merging(
      "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4",
      "https://www.google.com/images/branding/"
      "googlelogo/2x/googlelogo_color_272x92dp.png",
      "Fake Customer",
  )

```

--------------------------------

### Create Linked Sheets Chart in Google Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/add-chart_hl=th

Demonstrates how to embed a Google Sheets chart into a Google Slides presentation using Python. The chart is configured with 'LINKED' mode, allowing for updates from the source spreadsheet. This function requires Google authentication and the `google-api-python-client` library.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def create_sheets_chart(
    presentation_id, page_id, spreadsheet_id, sheet_chart_id
):
  """
  create_sheets_chart the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    slides_service = build("slides", "v1", credentials=creds)
    # Embed a Sheets chart (indicated by the spreadsheet_id and
    # sheet_chart_id) onto a page in the presentation.
    # Setting the linking mode as "LINKED" allows the
    # chart to be refreshed if the Sheets version is updated.

    emu4m = {"magnitude": 4000000, "unit": "EMU"}

    presentation_chart_id = "MyEmbeddedChart"
    requests = [
        {
            "createSheetsChart": {
                "objectId": presentation_chart_id,
                "spreadsheetId": spreadsheet_id,
                "chartId": sheet_chart_id,
                "linkingMode": "LINKED",
                "elementProperties": {
                    "pageObjectId": page_id,
                    "size": {"height": emu4m, "width": emu4m},
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": 100000,
                        "translateY": 100000,

```

--------------------------------

### Create Presentation in Python

Source: https://developers.google.com/workspace/slides/api/guides/presentations_hl=de

Creates a new Google Slides presentation with a specified title using the Google Slides API in Python. It loads pre-authorized user credentials, builds the Slides service, and sends a request to create the presentation. It includes error handling for API exceptions and prints the ID of the newly created presentation.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def create_presentation(title):
  """
  Creates the Presentation the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    service = build("slides", "v1", credentials=creds)

    body = {"title": title}
    presentation = service.presentations().create(body=body).execute()
    print(
        f"Created presentation with ID:{(presentation.get('presentationId'))}"
    )
    return presentation

  except HttpError as error:
    print(f"An error occurred: {error}")
    print("presentation not created")
    return error


if __name__ == "__main__":
  # Put the title of the presentation

  create_presentation("finalp")

```

--------------------------------

### Create a Slide in Google Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/create-slide_hl=de

This Python snippet demonstrates how to create a new slide in a Google Slides presentation using the `batchUpdate` method. It requires the `google-api-python-client` library and authenticated credentials. The function takes a presentation ID and a page ID, and adds a slide with the 'TITLE_AND_TWO_COLUMNS' layout.

```python
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
import google.auth

def create_slide(presentation_id, page_id):
  """
  Creates the Presentation the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    service = build("slides", "v1", credentials=creds)
    # Add a slide at index 1 using the predefined
    # 'TITLE_AND_TWO_COLUMNS' layout and the ID page_id.
    requests = [
        {
            "createSlide": {
                "objectId": page_id,
                "insertionIndex": "1",
                "slideLayoutReference": {
                    "predefinedLayout": "TITLE_AND_TWO_COLUMNS"
                },
            }
        }
    ]

    # If you wish to populate the slide with elements,
    # add element create requests here, using the page_id.

    # Execute the request.
    body = {"requests": requests}
    response = (
        service.presentations()
        .batchUpdate(presentationId=presentation_id, body=body)
        .execute()
    )
    create_slide_response = response.get("replies")[0].get("createSlide")
    print(f"Created slide with ID:{(create_slide_response.get('objectId'))}")
  except HttpError as error:
    print(f"An error occurred: {error}")
    print("Slides not created")
    return error

  return response


if __name__ == "__main__":
  # Put the presentation_id, Page_id of slides whose list needs
  # to be submitted.
  create_slide("12SQU9Ik-ShXecJoMtT-LlNwEPiFR7AadnxV2KiBXCnE", "My4ndpage")
```

--------------------------------

### Update Text Style - Python

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=fr

This Python snippet shows how to update text styles within a Google Slides presentation. It uses the google-api-python-client library to authenticate and interact with the Slides API. The function defines requests to apply bold, italics, font changes, font size, color, and hyperlinks to specific text ranges within a shape.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def text_style_update(presentation_id, shape_id):
  """
  create_sheets_chart the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    service = build("slides", "v1", credentials=creds)
    # Update the text style so that the first 5 characters are bolded
    # and italicized, the next 5 are displayed in blue 14 pt Times
    # New Roman font, and the next 5 are hyperlinked.
    requests = [
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 0,
                    "endIndex": 5,
                },
                "style": {"bold": True, "italic": True},
                "fields": "bold,italic",
            }
        },
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 5,
                    "endIndex": 10,
                },
                "style": {
                    "fontFamily": "Times New Roman",
                    "fontSize": {"magnitude": 14, "unit": "PT"},
                    "foregroundColor": {
                        "opaqueColor": {
                            "rgbColor": {
                                "blue": 1.0,
                                "green": 0.0,
                                "red": 0.0,
                            }
                        }
                    },
                },
                "fields": "foregroundColor,fontFamily,fontSize",
            }
        },
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 10,
                    "endIndex": 15,
                },
                # Additional code for hyperlink is missing in the provided snippet.
            }
        },
    ]

    # Call the Slides API to update the presentation.
    body = {"requests": requests}
    response = service.presentations().batchUpdate(presentationId=presentation_id, body=body).execute()
    print(f"Updated text style for shape with ID: {shape_id}")
    return response
  except HttpError as error):
    print(f"An API error occurred: {error}")
    return None

```

--------------------------------

### Create Bulleted Text in Google Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling

This Python snippet demonstrates how to add bullet points to a shape in a Google Slides presentation using the Slides API. It handles authentication and defines the structure for requests to modify paragraph bullets. Ensure you have the necessary Google Cloud credentials configured.

```Python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def create_bulleted_text(presentation_id, shape_id):
  """
  Run create_bulleted_text the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    slides_service = build("slides", "v1", credentials=creds)
    # Add arrow-diamond-disc bullets to all text in the shape.
    requests = [
        {
            "createParagraphBullets": {
                "objectId": shape_id,

```

--------------------------------

### Image Merging in Slides API (Python)

Source: https://developers.google.com/workspace/slides/api/guides/merge_hl=he

This Python snippet demonstrates how to merge images into a Google Slides presentation. It duplicates a template presentation using the Drive API, defines requests to replace shapes containing specific text with images, executes these requests using the Slides API's batchUpdate method, and counts the occurrences changed. It requires `google-api-python-client` and `google-auth` libraries.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def image_merging(template_presentation_id, image_url, customer_name):
  """image_merging require template_presentation_id,
  image_url and customer_name
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    slides_service = build("slides", "v1", credentials=creds)
    drive_service = build("drive", "v3", credentials=creds)
    logo_url = image_url

    customer_graphic_url = image_url

    # Duplicate the template presentation using the Drive API.
    copy_title = customer_name + " presentation"
    drive_response = (
        drive_service.files()
        .copy(fileId=template_presentation_id, body={"name": copy_title})
        .execute()
    )
    presentation_copy_id = drive_response.get("id")

    # Create the image merge (replaceAllShapesWithImage) requests.
    requests = []
    requests.append(
        {
            "replaceAllShapesWithImage": {
                "imageUrl": logo_url,
                "replaceMethod": "CENTER_INSIDE",
                "containsText": {
                    "text": "{{company-logo}}",
                    "matchCase": True,
                },
            }
        }
    )
    requests.append(
        {
            "replaceAllShapesWithImage": {
                "imageUrl": customer_graphic_url,
                "replaceMethod": "CENTER_INSIDE",
                "containsText": {
                    "text": "{{customer-graphic}}",
                    "matchCase": True,
                },
            }
        }
    )

    # Execute the requests.
    body = {"requests": requests}
    response = (
        slides_service.presentations()
        .batchUpdate(presentationId=presentation_copy_id, body=body)
        .execute()
    )

    # Count the number of replacements made.
    num_replacements = 0

    for reply in response.get("replies"):
      # add below line

      if reply.get("occurrencesChanged") is not None:
        # end tag
        num_replacements += reply.get("replaceAllShapesWithImage").get(
            "occurrencesChanged"
        )

    print(f"Created merged presentation with ID:{presentation_copy_id}")
    print(f"Replaced {num_replacements} shapes with images")
  except HttpError as error:
    print(f"An error occurred: {error}")
    print("Images is not merged")
    return error

  return response


if __name__ == "__main__":
  # Put the template_presentation_id, image_url and customer_name

  image_merging(
      "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4",
      "https://www.google.com/images/branding/"
      "googlelogo/2x/googlelogo_color_272x92dp.png",
      "Fake Customer",
  )

```

--------------------------------

### Create Slide using Python

Source: https://developers.google.com/workspace/slides/api/guides/create-slide

This snippet illustrates the basic setup for using the Google Slides API with Python, including authentication and importing necessary libraries. It prepares for creating a slide but does not include the full slide creation logic.

```APIDOC
## GET /presentations/{presentationId}

### Description
This Python code snippet shows how to initialize the Google Slides API client and set up authentication. It's a precursor to making API calls to manage presentations, such as creating slides.

### Method
GET (for initializing service, actual slide creation would be POST to batchUpdate)

### Endpoint
(Implicit, used for service initialization)

### Parameters
(None for initialization, authentication is handled separately)

### Request Example
```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def main():
    # Authenticate and build the Slides service object.
    creds, _ = google.auth.default(
        scopes=["https://www.googleapis.com/auth/presentations"]
    )
    service = build("slides", "v1", credentials=creds)

    # Further code to call batchUpdate to create a slide would go here.
    # Example:
    # presentation_id = "YOUR_PRESENTATION_ID"
    # ... construct requests ...
    # body = {"requests": requests}
    # result = service.presentations().batchUpdate(presentationId=presentation_id, body=body).execute()
    # print(result)

if __name__ == "__main__":
    main()
```

### Response
(The provided snippet is for initialization and does not include a direct API response. A successful `batchUpdate` call would return a `BatchUpdatePresentationResponse`.)

#### Success Response (200 for batchUpdate)
- **replies** (array) - A list of replies to the requests in the batch update.
  - **createSlide** (object) - The result of the createSlide request.
    - **objectId** (string) - The ID of the newly created slide.

#### Response Example (for batchUpdate)
```json
{
  "replies": [
    {
      "createSlide": {
        "objectId": "a1b2c3d4-1234-5678-90ab-cdef12345678"
      }
    }
  ]
}
```
```

--------------------------------

### Create Bulleted Text in Google Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=it

This Python snippet demonstrates how to add bulleted text to a specific shape within a Google Slides presentation. It requires the presentation ID and the shape ID as input. The function `create_bulleted_text` is called to perform the operation.

```python
if __name__ == "__main__":
  # Put the presentation_id and shape_id
  # to be submitted.
  create_bulleted_text(
      "1VD1xmi1-9DonI4zmCKENTzlVxIL5SdGGTmbHmnBjQ1E", "MyTextBox_9"
  )
```

--------------------------------

### Create Slide in Google Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/create-slide_hl=ar

This Python snippet demonstrates how to create a new slide in a Google Slides presentation. It uses the `google-api-python-client` library to interact with the Slides API. The function requires the presentation ID and a page ID for the new slide. It handles potential HTTP errors during the API call.

```python
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def create_slide(presentation_id, page_id):
  """
  Creates the Presentation the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    service = build("slides", "v1", credentials=creds)
    # Add a slide at index 1 using the predefined
    # 'TITLE_AND_TWO_COLUMNS' layout and the ID page_id.
    requests = [
        {
            "createSlide": {
                "objectId": page_id,
                "insertionIndex": "1",
                "slideLayoutReference": {
                    "predefinedLayout": "TITLE_AND_TWO_COLUMNS"
                },
            }
        }
    ]

    # If you wish to populate the slide with elements,
    # add element create requests here, using the page_id.

    # Execute the request.
    body = {"requests": requests}
    response = (
        service.presentations()
        .batchUpdate(presentationId=presentation_id, body=body)
        .execute()
    )
    create_slide_response = response.get("replies")[0].get("createSlide")
    print(f"Created slide with ID:{(create_slide_response.get('objectId'))}")
  except HttpError as error:
    print(f"An error occurred: {error}")
    print("Slides not created")
    return error

  return response


if __name__ == "__main__":
  # Put the presentation_id, Page_id of slides whose list needs
  # to be submitted.
  create_slide("12SQU9Ik-ShXecJoMtT-LlNwEPiFR7AadnxV2KiBXCnE", "My4ndpage")
```

--------------------------------

### Create Slide with Python

Source: https://developers.google.com/workspace/slides/api/guides/create-slide_hl=he

This Python snippet demonstrates how to create a new slide in a Google Slides presentation using the Slides API. It requires authentication credentials and specifies the presentation ID, the desired slide ID, and the layout for the new slide. Error handling for API requests is included.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def create_slide(presentation_id, page_id):
  """
  Creates the Presentation the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    service = build("slides", "v1", credentials=creds)
    # Add a slide at index 1 using the predefined
    # 'TITLE_AND_TWO_COLUMNS' layout and the ID page_id.
    requests = [
        {
            "createSlide": {
                "objectId": page_id,
                "insertionIndex": "1",
                "slideLayoutReference": {
                    "predefinedLayout": "TITLE_AND_TWO_COLUMNS"
                },
            }
        }
    ]

    # If you wish to populate the slide with elements,
    # add element create requests here, using the page_id.

    # Execute the request.
    body = {"requests": requests}
    response = (
        service.presentations()
        .batchUpdate(presentationId=presentation_id, body=body)
        .execute()
    )
    create_slide_response = response.get("replies")[0].get("createSlide")
    print(f"Created slide with ID:{(create_slide_response.get('objectId'))}")
  except HttpError as error:
    print(f"An error occurred: {error}")
    print("Slides not created")
    return error

  return response


if __name__ == "__main__":
  # Put the presentation_id, Page_id of slides whose list needs
  # to be submitted.
  create_slide("12SQU9Ik-ShXecJoMtT-LlNwEPiFR7AadnxV2KiBXCnE", "My4ndpage")

```

--------------------------------

### Create Textbox with Text in Python - Google Slides API

Source: https://developers.google.com/workspace/slides/api/guides/add-shape_hl=fa

This Python snippet demonstrates how to create a textbox and insert text into it using the Google Slides API. It requires the `google-api-python-client` library. The function takes a presentation ID and page ID as input and returns the API response or an error.

```python
from googleapiclient.errors import HttpError

def create_textbox_with_text(presentation_id, page_id):
    """Creates a textbox with text on the presentation.

    Args:
        presentation_id: The ID of the presentation to update.
        page_id: The ID of the page to insert the textbox into.

    Returns:
        An HttpError object or the response from the batchUpdate method.
    """
    # Define the size of the textbox.
    pt350 = {
        "magnitude": 350,
        "unit": "PT",
    }

    # Define the requests for creating the textbox and inserting text.
    requests = [
        {
            "createShape": {
                "objectId": "MyTextBox_01",
                "shapeType": "TEXT_BOX",
                "elementProperties": {
                    "pageObjectId": page_id,
                    "size": {
                        "height": pt350,
                        "width": pt350,
                    },
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": 350,
                        "translateY": 100,
                        "unit": "PT",
                    },
                },
            }
        },
        {
            "insertText": {
                "objectId": "MyTextBox_01",
                "insertionIndex": 0,
                "text": "New Box Text Inserted!",
            }
        },
    ]

    # Execute the request.
    body = {"requests": requests}
    try:
        response = (
            service.presentations()
            .batchUpdate(presentationId=presentation_id, body=body)
            .execute()
        )
        create_shape_response = response.get("replies")[0].get("createShape")
        print(f"Created textbox with ID:{(create_shape_response.get('objectId'))}")
        return response
    except HttpError as error:
        print(f"An error occurred: {error}")
        return error


if __name__ == "__main__":
    # Put the presentation_id, Page_id of slides whose list needs
    # to be submitted.
    create_textbox_with_text(
        "12SQU9Ik-ShXecJoMtT-LlNwEPiFR7AadnxV2KiBXCnE", "Myfirstpage"
    )

```

--------------------------------

### Python: Image Merging in Slides Presentation

Source: https://developers.google.com/workspace/slides/api/guides/merge_hl=es-419

This Python snippet illustrates how to merge images into a Google Slides presentation by replacing shapes. It duplicates a template presentation using the Drive API and then uses the Slides API to replace specific shapes identified by text placeholders with provided image URLs. It handles potential HTTP errors during the process.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def image_merging(template_presentation_id, image_url, customer_name):
  """image_merging require template_presentation_id,
  image_url and customer_name
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    slides_service = build("slides", "v1", credentials=creds)
    drive_service = build("drive", "v3", credentials=creds)
    logo_url = image_url

    customer_graphic_url = image_url

    # Duplicate the template presentation using the Drive API.
    copy_title = customer_name + " presentation"
    drive_response = (
        drive_service.files()
        .copy(fileId=template_presentation_id, body={"name": copy_title})
        .execute()
    )
    presentation_copy_id = drive_response.get("id")

    # Create the image merge (replaceAllShapesWithImage) requests.
    requests = []
    requests.append(
        {
            "replaceAllShapesWithImage": {
                "imageUrl": logo_url,
                "replaceMethod": "CENTER_INSIDE",
                "containsText": {
                    "text": "{{company-logo}}",
                    "matchCase": True,
                },
            }
        }
    )
    requests.append(
        {
            "replaceAllShapesWithImage": {
                "imageUrl": customer_graphic_url,
                "replaceMethod": "CENTER_INSIDE",
                "containsText": {
                    "text": "{{customer-graphic}}",
                    "matchCase": True,
                },
            }
        }
    )

    # Execute the requests.
    body = {"requests": requests}
    response = (
        slides_service.presentations()
        .batchUpdate(presentationId=presentation_copy_id, body=body)
        .execute()
    )

    # Count the number of replacements made.
    num_replacements = 0

    for reply in response.get("replies"):
      # add below line

      if reply.get("occurrencesChanged") is not None:
        # end tag
        num_replacements += reply.get("replaceAllShapesWithImage").get(
            "occurrencesChanged"
        )

    print(f"Created merged presentation with ID:{presentation_copy_id}")
    print(f"Replaced {num_replacements} shapes with images")
  except HttpError as error:
    print(f"An error occurred: {error}")
    print("Images is not merged")
    return error

  return response


if __name__ == "__main__":
  # Put the template_presentation_id, image_url and customer_name

  image_merging(
      "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4",
      "https://www.google.com/images/branding/" \
      "googlelogo/2x/googlelogo_color_272x92dp.png",
      "Fake Customer",
  )

```

--------------------------------

### Replace Text in Shape - Python

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=es-419

This Python snippet replaces existing text in a specified shape within a Google Slides presentation with new text. It uses the Google Slides API and requires authentication. The function takes the presentation ID, shape ID, and the replacement text as input.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def simple_text_replace(presentation_id, shape_id, replacement_text):
  """
  Run simple_text_replace the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    slides_service = build("slides", "v1", credentials=creds)
    # Remove existing text in the shape, then insert new text.
    requests = []
    requests.append(
        {"deleteText": {"objectId": shape_id, "textRange": {"type": "ALL"}}}
    )
    requests.append(
        {
            "insertText": {
                "objectId": shape_id,
                "insertionIndex": 0,
                "text": replacement_text,
            }
        }
    )

    # Execute the requests.
    body = {"requests": requests}
    response = (
        slides_service.presentations()
        .batchUpdate(presentationId=presentation_id, body=body)
        .execute()
    )
    print(f"Replaced text in shape with ID: {shape_id}")
    return response
  except HttpError as error:
    print(f"An error occurred: {error}")
    print("Text is not merged")
    return error


if __name__ == "__main__":
  # Put the presentation_id, shape_id and replacement_text
  simple_text_replace(
      "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4",
      "MyTextBox_6",
      "GWSpace_now",
  )
```

--------------------------------

### Python: Merge Images into Presentation Shapes

Source: https://developers.google.com/workspace/slides/api/guides/merge_hl=pt-br

This Python function, `image_merging`, duplicates a template presentation and merges specified images into shapes within the copied presentation. It uses the Google Drive API to copy the template and the Slides API to perform the image replacements. The function requires the template presentation ID, the URL of the image to merge, and the customer's name for titling.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def image_merging(template_presentation_id, image_url, customer_name):
  """image_merging require template_presentation_id,
  image_url and customer_name
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    slides_service = build("slides", "v1", credentials=creds)
    drive_service = build("drive", "v3", credentials=creds)
    logo_url = image_url

    customer_graphic_url = image_url

    # Duplicate the template presentation using the Drive API.
    copy_title = customer_name + " presentation"
    drive_response = (
        drive_service.files()
        .copy(fileId=template_presentation_id, body={\"name\": copy_title})
        .execute()
    )
    presentation_copy_id = drive_response.get("id")

    # Create the image merge (replaceAllShapesWithImage) requests.
    requests = []
    requests.append(
        {
            "replaceAllShapesWithImage": {
                "imageUrl": logo_url,
                "replaceMethod": "CENTER_INSIDE",
                "containsText": {
                    "text": "{{company-logo}}",
                    "matchCase": True,
                },
            }
        }
    )
    requests.append(
        {
            "replaceAllShapesWithImage": {
                "imageUrl": customer_graphic_url,
                "replaceMethod": "CENTER_INSIDE",
                "containsText": {
                    "text": "{{customer-graphic}}",
                    "matchCase": True,
                },
            }
        }
    )

    # Execute the requests.
    body = {"requests": requests}
    response = (
        slides_service.presentations()
        .batchUpdate(presentationId=presentation_copy_id, body=body)
        .execute()
    )

    # Count the number of replacements made.
    num_replacements = 0

    for reply in response.get("replies"):
      # add below line

      if reply.get("occurrencesChanged") is not None:
        # end tag
        num_replacements += reply.get("replaceAllShapesWithImage").get(
            "occurrencesChanged"
        )

    print(f"Created merged presentation with ID:{presentation_copy_id}")
    print(f"Replaced {num_replacements} shapes with images")
  except HttpError as error:
    print(f"An error occurred: {error}")
    print("Images is not merged")
    return error

  return response


if __name__ == "__main__":
  # Put the template_presentation_id, image_url and customer_name

  image_merging(
      "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4",
      "https://www.google.com/images/branding/"
      "googlelogo/2x/googlelogo_color_272x92dp.png",
      "Fake Customer",
  )

```

--------------------------------

### Replace Shapes with Images in Google Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/merge_hl=ar

This Python snippet demonstrates how to duplicate a presentation template and then replace specific shapes within it with images based on defined placeholders. It utilizes the Google Drive API for duplication and the Google Slides API for batch updates. It returns the Slides API response and prints the number of replacements made.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def image_merging(template_presentation_id, image_url, customer_name):
  """image_merging require template_presentation_id,
  image_url and customer_name
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/
  identity for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    slides_service = build("slides", "v1", credentials=creds)
    drive_service = build("drive", "v3", credentials=creds)
    logo_url = image_url

    customer_graphic_url = image_url

    # Duplicate the template presentation using the Drive API.
    copy_title = customer_name + " presentation"
    drive_response = (
        drive_service.files()
        .copy(fileId=template_presentation_id, body={"name": copy_title})
        .execute()
    )
    presentation_copy_id = drive_response.get("id")

    # Create the image merge (replaceAllShapesWithImage) requests.
    requests = []
    requests.append(
        {
            "replaceAllShapesWithImage": {
                "imageUrl": logo_url,
                "replaceMethod": "CENTER_INSIDE",
                "containsText": {
                    "text": "{{company-logo}}",
                    "matchCase": True,
                },
            }
        }
    )
    requests.append(
        {
            "replaceAllShapesWithImage": {
                "imageUrl": customer_graphic_url,
                "replaceMethod": "CENTER_INSIDE",
                "containsText": {
                    "text": "{{customer-graphic}}",
                    "matchCase": True,
                },
            }
        }
    )

    # Execute the requests.
    body = {"requests": requests}
    response = (
        slides_service.presentations()
        .batchUpdate(presentationId=presentation_copy_id, body=body)
        .execute()
    )

    # Count the number of replacements made.
    num_replacements = 0

    for reply in response.get("replies"):
      # add below line

      if reply.get("occurrencesChanged") is not None:
        # end tag
        num_replacements += reply.get("replaceAllShapesWithImage").get(
            "occurrencesChanged"
        )

    print(f"Created merged presentation with ID:{presentation_copy_id}")
    print(f"Replaced {num_replacements} shapes with images")
  except HttpError as error:
    print(f"An error occurred: {error}")
    print("Images is not merged")
    return error

  return response


if __name__ == "__main__":
  # Put the template_presentation_id, image_url and customer_name

  image_merging(
      "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4",
      "https://www.google.com/images/branding/" \
      "googlelogo/2x/googlelogo_color_272x92dp.png",
      "Fake Customer",
  )

```

--------------------------------

### Create textbox with text in Python

Source: https://developers.google.com/workspace/slides/api/guides/add-shape_hl=hi

This Python snippet demonstrates how to create a textbox with custom text content on a Google Slide. It uses the Google Slides API to send a batch update request. Ensure you have authenticated and initialized the Slides API service.

```python
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def create_textbox_with_text(presentation_id, page_id):
    # Assume 'service' is an authenticated Google Slides API service object.
    # Example: 
    # creds = Credentials.from_authorized_user_file('token.json', SCOPES)
    # service = build('slides', 'v1', credentials=creds)

    requests = [
        {
            "createShape": {
                "objectId": "MyTextBox_01",
                "shapeType": "TEXT_BOX",
                "rect": {
                    "shape": {
                        "origin": {
                            "x": 350,
                            "y": 100,
                            "unit": "PT"
                        },
                        "extent": {
                            "width": 350,
                            "height": 350,
                            "unit": "PT"
                        }
                    }
                }
            }
        },
        {
            "insertText": {
                "objectId": "MyTextBox_01",
                "text": "New Box Text Inserted!",
                "insertionIndex": 0
            }
        }
    ]

    # Execute the request.
    body = {"requests": requests}
    try:
        response = (
            service.presentations()
            .batchUpdate(presentationId=presentation_id, body=body)
            .execute()
        )
        create_shape_response = response.get("replies")[0].get("createShape")
        print(f"Created textbox with ID:{(create_shape_response.get('objectId'))}")
    except HttpError as error:
        print(f"An error occurred: {error}")
        return error

    return response


if __name__ == "__main__":
  # Put the presentation_id, Page_id of slides whose list needs
  # to be submitted.
  create_textbox_with_text(
      "12SQU9Ik-ShXecJoMtT-LlNwEPiFR7AadnxV2KiBXCnE", "Myfirstpage"
  )

```

--------------------------------

### Create Textbox with Text in Python - Slides API

Source: https://developers.google.com/workspace/slides/api/guides/add-shape_hl=es-419

This Python snippet demonstrates how to create a textbox and insert text into it using the Google Slides API. It requires the `google-api-python-client` library. The function takes a presentation ID and page ID as input and outputs the ID of the created textbox.

```Python
from googleapiclient.errors import HttpError

def create_textbox_with_text(presentation_id, page_id):
    """Creates a textbox with text in a presentation.

    Args:
        presentation_id: The ID of the presentation to update.
        page_id: The ID of the page to add the textbox to.

    Returns:
        The response from the batchUpdate method, or an HttpError if an error occurs.
    """
    try:
        # Define the textbox properties and text content.
        requests = [
            {
                'createShape': {
                    'objectId': 'MyTextBox_01',
                    'shapeType': 'TEXT_BOX',
                    'elementProperties': {
                        'pageObjectId': page_id,
                        'size': {
                            'height': {
                                'magnitude': 350,
                                'unit': 'PT'
                            },
                            'width': {
                                'magnitude': 350,
                                'unit': 'PT'
                            }
                        },
                        'transform': {
                            'scaleX': 1,
                            'scaleY': 1,
                            'translateX': 350,
                            'translateY': 100,
                            'unit': 'PT'
                        }
                    }
                }
            },
            {
                'insertText': {
                    'objectId': 'MyTextBox_01',
                    'insertionIndex': 0,
                    'text': 'New Box Text Inserted!'
                }
            }
        ]

        # Execute the request.
        body = {'requests': requests}
        response = (
            service.presentations()
            .batchUpdate(presentationId=presentation_id, body=body)
            .execute()
        )
        create_shape_response = response.get('replies')[0].get('createShape')
        print(f'Created textbox with ID:{(create_shape_response.get('objectId'))}')
    except HttpError as error:
        print(f'An error occurred: {error}')

        return error

    return response


if __name__ == '__main__':
  # Put the presentation_id, Page_id of slides whose list needs
  # to be submitted.
  create_textbox_with_text(
      "12SQU9Ik-ShXecJoMtT-LlNwEPiFR7AadnxV2KiBXCnE", "Myfirstpage"
  )
```

--------------------------------

### Create Textbox with Text in Python

Source: https://developers.google.com/workspace/slides/api/guides/add-shape_hl=de

This Python snippet demonstrates how to create a new textbox and insert text into it using the Google Slides API. It requires the `google-api-python-client` library and authentication with appropriate scopes. The function takes a presentation ID and page ID as input and outputs the ID of the created textbox.

```python
from googleapiclient.errors import HttpError

def create_textbox_with_text(presentation_id, page_id):
    """Create a textbox with text.Slides API.

    Args:
        presentation_id: The ID of the presentation to update.
        page_id: The ID of the page where the textbox will be created.

    Returns:
        The response from the batchUpdate method.
        An error if the API call fails.
    """

    # Define the textbox and text to insert.
    requests = [
        {
            "createShape": {
                "objectId": "MyTextBox_01",
                "shapeType": "TEXT_BOX",
                "elementProperties": {
                    "pageObjectId": page_id,
                    "size": {
                        "height": {
                            "magnitude": 350,
                            "unit": "PT"
                        },
                        "width": {
                            "magnitude": 350,
                            "unit": "PT"
                        }
                    },
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": 350,
                        "translateY": 100,
                        "unit": "PT"
                    }
                }
            }
        },
        {
            "insertText": {
                "objectId": "MyTextBox_01",
                "insertionIndex": 0,
                "text": "New Box Text Inserted!"
            }
        },
    ]

    # Execute the request.
    body = {"requests": requests}
    try:
        response = (
            service.presentations().batchUpdate(presentationId=presentation_id, body=body)
            .execute()
        )
        create_shape_response = response.get("replies")[0].get("createShape")
        print(f"Created textbox with ID:{(create_shape_response.get('objectId'))}")
    except HttpError as error:
        print(f"An error occurred: {error}")

        return error

    return response


if __name__ == "__main__":
  # Put the presentation_id, Page_id of slides whose list needs
  # to be submitted.
  create_textbox_with_text(
      "12SQU9Ik-ShXecJoMtT-LlNwEPiFR7AadnxV2KiBXCnE", "Myfirstpage"
  )

```

--------------------------------

### Replace Text in Shape (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=ru

This Python code snippet shows how to replace text in a Google Slides shape. It defines a function `simple_text_replace` that takes the presentation ID, shape ID, and the replacement text as arguments. It constructs a batch update request to delete existing text and insert new text using the Google Slides API client library. Dependencies include `google-api-python-client`. The function returns the API response.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def simple_text_replace(presentation_id, shape_id, replacement_text):
  """
  Run simple_text_replace the user has access to.
  """
```

--------------------------------

### Create Textbox with Text - Python

Source: https://developers.google.com/workspace/slides/api/guides/add-shape_hl=tr

Creates a square textbox with specified text on a given page ID in a Google Slides presentation using Python. It leverages the google-api-python-client library to build the Slides service and execute a batch update request. Ensure that Google Cloud authentication is configured.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def create_textbox_with_text(presentation_id, page_id):
  """
  Creates the textbox with text, the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    service = build("slides", "v1", credentials=creds)
    # Create a new square textbox, using the supplied element ID.
    element_id = "MyTextBox_10"
    pt350 = {"magnitude": 350, "unit": "PT"}
    requests = [
        {
            "createShape": {
                "objectId": element_id,
                "shapeType": "TEXT_BOX",
                "elementProperties": {
                    "pageObjectId": page_id,
                    "size": {"height": pt350, "width": pt350},
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": 350,
                        "translateY": 100,
                        "unit": "PT",
                    },
                },
            }
        },
        # Insert text into the box, using the supplied element ID.
        {
            "insertText": {
                "objectId": element_id,
                "insertionIndex": 0,
                "text": "New Box Text Inserted!",
            }
        },
    ]

    # Execute the request.
    body = {"requests": requests}
    response = (
        service.presentations()
        .batchUpdate(presentationId=presentation_id, body=body)
        .execute()
    )
    # Print the object ID of the created textbox.
    for reply in response.get("replies"):
      if "createShape" in reply:
        print(f"Created textbox with ID: {reply.get('createShape').get('objectId')}")
    return response
  except HttpError as error:
    print(error)
    return None

```

--------------------------------

### Create Slide in Google Slides with Python

Source: https://developers.google.com/workspace/slides/api/guides/create-slide_hl=ja

This Python snippet demonstrates how to create a new slide in a Google Slides presentation using the Slides API. It loads pre-authorized credentials, builds the Slides service, and constructs a batch update request to add a slide with a predefined layout. Error handling for HTTP requests is included.

```python
from google.apps.slides.v1.client import slides_service
from google.protobuf.json_format import MessageToJson
from google.protobuf.struct_pb2 import Struct

def create_slide(presentation_id: str, page_id: str):
    creds, _ = google.auth.default()
    # pylint: disable=maybe-no-member
    try:
        service = build("slides", "v1", credentials=creds)
        # Add a slide at index 1 using the predefined
        # 'TITLE_AND_TWO_COLUMNS' layout and the ID page_id.
        requests = [
            {
                "createSlide": {
                    "objectId": page_id,
                    "insertionIndex": "1",
                    "slideLayoutReference": {
                        "predefinedLayout": "TITLE_AND_TWO_COLUMNS"
                    },
                }
            }
        ]

        # If you wish to populate the slide with elements,
        # add element create requests here, using the page_id.

        # Execute the request.
        body = {"requests": requests}
        response = (
            service.presentations()
            .batchUpdate(presentationId=presentation_id, body=body)
            .execute()
        )
        create_slide_response = response.get("replies")[0].get("createSlide")
        print(f"Created slide with ID:{(create_slide_response.get('objectId'))}")
    except HttpError as error:
        print(f"An error occurred: {error}")
        print("Slides not created")
        return error

    return response


if __name__ == "__main__":
    # Put the presentation_id, Page_id of slides whose list needs
    # to be submitted.
    create_slide("12SQU9Ik-ShXecJoMtT-LlNwEPiFR7AadnxV2KiBXCnE", "My4ndpage")
```

--------------------------------

### Replace Text in Shape - Python

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=zh-cn

Replaces existing text within a specified shape in a Google Slides presentation. It first deletes all existing text and then inserts new text at the beginning. Requires the `google-api-python-client` library and authentication credentials.

```python
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

creds, _ = google.auth.default()
# pylint: disable=maybe-no-member
try:
  slides_service = build("slides", "v1", credentials=creds)
  # Remove existing text in the shape, then insert new text.
  requests = []
  requests.append(
      {"deleteText": {"objectId": shape_id, "textRange": {"type": "ALL"}}}
  )
  requests.append(
      {
          "insertText": {
              "objectId": shape_id,
              "insertionIndex": 0,
              "text": replacement_text,
          }
      }
  )

  # Execute the requests.
  body = {"requests": requests}
  response = (
      slides_service.presentations()
      .batchUpdate(presentationId=presentation_id, body=body)
      .execute()
  )
  print(f"Replaced text in shape with ID: {shape_id}")
  return response
except HttpError as error:
  print(f"An error occurred: {error}")
  print("Text is not merged")
  return error
```

--------------------------------

### Create Slide in Google Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/create-slide_hl=zh-cn

This Python snippet demonstrates how to create a new slide with a predefined layout ('TITLE_AND_TWO_COLUMNS') in a Google Slides presentation. It uses the google-api-python-client library and requires user credentials to be pre-authorized. The function takes presentation and page IDs as input and returns the API response or an error.

```python
from google.apps.script.container.ui import Ui
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def create_slide(presentation_id, page_id):
  """
  Creates a slide in a presentation with a predefined layout.

  Args:
    presentation_id: The ID of the presentation to add the slide to.
    page_id: The ID for the new slide.

  Returns:
    The API response from the batchUpdate method, or an HttpError if an error occurred.
  """
  # Load pre-authorized user credentials from the environment.
  # TODO(developer) - See https://developers.google.com/identity
  # for guides on implementing OAuth2 for the application.
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    service = build("slides", "v1", credentials=creds)
    # Add a slide at index 1 using the predefined
    # 'TITLE_AND_TWO_COLUMNS' layout and the ID page_id.
    requests = [
        {
            "createSlide": {
                "objectId": page_id,
                "insertionIndex": "1",
                "slideLayoutReference": {
                    "predefinedLayout": "TITLE_AND_TWO_COLUMNS"
                },
            }
        }
    ]

    # If you wish to populate the slide with elements,
    # add element create requests here, using the page_id.

    # Execute the request.
    body = {"requests": requests}
    response = (
        service.presentations()
        .batchUpdate(presentationId=presentation_id, body=body)
        .execute()
    )
    create_slide_response = response.get("replies")[0].get("createSlide")
    print(f"Created slide with ID:{(create_slide_response.get('objectId'))}")
  except HttpError as error:
    print(f"An error occurred: {error}")
    print("Slides not created")
    return error

  return response


if __name__ == "__main__":
  # Put the presentation_id, Page_id of slides whose list needs
  # to be submitted.
  create_slide("12SQU9Ik-ShXecJoMtT-LlNwEPiFR7AadnxV2KiBXCnE", "My4ndpage")
```

--------------------------------

### Update Text Style in Google Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=it

This Python function updates the text style of a shape within a Google Slides presentation. It applies bold and italic formatting, changes font family, size, and color, and applies a hyperlink to specific text ranges. It uses the google-api-python-client library and requires user authentication.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def text_style_update(presentation_id, shape_id):
  """
  create_sheets_chart the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    service = build("slides", "v1", credentials=creds)
    # Update the text style so that the first 5 characters are bolded
    # and italicized, the next 5 are displayed in blue 14 pt Times
    # New Roman font, and the next 5 are hyperlinked.
    requests = [
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 0,
                    "endIndex": 5,
                },
                "style": {"bold": True, "italic": True},
                "fields": "bold,italic",
            }
        },
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 5,
                    "endIndex": 10,
                },
                "style": {
                    "fontFamily": "Times New Roman",
                    "fontSize": {"magnitude": 14, "unit": "PT"},
                    "foregroundColor": {
                        "opaqueColor": {
                            "rgbColor": {
                                "blue": 1.0,
                                "green": 0.0,
                                "red": 0.0,
                            }
                        }
                    },
                },
                "fields": "foregroundColor,fontFamily,fontSize",
            }
        },
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 10,
                    "endIndex": 15,
                },

```

--------------------------------

### Replace all text with new text using Slides API

Source: https://developers.google.com/workspace/slides/api/guides/merge

Demonstrates how to use the `replaceAllText` request within the Slides API's `batchUpdate` method to replace all occurrences of a specific text string in a presentation. This is a powerful method for data merging as it simplifies the process compared to individual element manipulation.

```Python
def merge_text(presentation_id, tag_name, text_to_insert):
    """Replace all instances of a tag with new text in a presentation.

    Args:
        presentation_id: The ID of the presentation to update.
        tag_name: The placeholder tag to find (e.g., "{{account-holder-name}}").
        text_to_insert: The text to insert in place of the tag.
    """
    # Use the Slides API's batchUpdate method with a ReplaceAllTextRequest.
    requests = [
        {
            "replaceAllText": {
                "replaceText": text_to_insert,
                "containsText": {
                    "text": tag_name,
                    "matchCase": True
                }
            }
        }
    ]

    # Execute the batch update.
    slides_service.presentations().batchUpdate(
        presentationId=presentation_id, body={'requests': requests}).execute()
```

--------------------------------

### Create Image in Slides Presentation (Python)

Source: https://developers.google.com/workspace/slides/api/guides/add-image_hl=de

This Python snippet creates an image in a specified Google Slides presentation and page. It utilizes the google-auth and google-api-python-client libraries for authentication and API interaction. The image is fetched from a URL and its position and size are defined using EMU units. It includes error handling for API requests.

```Python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def create_image(presentation_id, page_id):
  """
  Creates images the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """

  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    service = build("slides", "v1", credentials=creds)
    # pylint: disable = invalid-name
    IMAGE_URL = (
        "https://www.google.com/images/branding/" 
        "googlelogo/2x/googlelogo_color_272x92dp.png"
    )
    # pylint: disable=invalid-name
    requests = []
    image_id = "MyImage_11"
    emu4M = {"magnitude": 4000000, "unit": "EMU"}
    requests.append(
        {
            "createImage": {
                "objectId": image_id,
                "url": IMAGE_URL,
                "elementProperties": {
                    "pageObjectId": page_id,
                    "size": {"height": emu4M, "width": emu4M},
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": 100000,
                        "translateY": 100000,
                        "unit": "EMU",
                    },
                },
            }
        }
    )

    # Execute the request.
    body = {"requests": requests}
    response = (
        service.presentations()
        .batchUpdate(presentationId=presentation_id, body=body)
        .execute()
    )
    create_image_response = response.get("replies")[0].get("createImage")
    print(f"Created image with ID: {(create_image_response.get('objectId'))}")

    return response
  except HttpError as error:
    print(f"An error occurred: {error}")
    print("Images not created")
    return error


if __name__ == "__main__":
  # Put the presentation_id, Page_id of slides whose list needs
  # to be submitted.
  create_image("12SQU9Ik-ShXecJoMtT-LlNwEPiFR7AadnxV2KiBXCnE", "My2ndpage")

```

--------------------------------

### Retrieve Google Slides Presentation Details using Python

Source: https://developers.google.com/workspace/slides/api/quickstart/python_hl=ru

This snippet shows how to authenticate, build a Slides API service object, retrieve a specific presentation by its ID, and then print the number of slides and elements within each slide. It requires the 'google-api-python-client' library and appropriate credentials.

```python
token.write(creds.to_json())
try:
  service = build("slides", "v1", credentials=creds)

  # Call the Slides API
  presentation = (
      service.presentations()
      .get(presentationId=PRESENTATION_ID)
      .execute()
  )
  slides = presentation.get("slides")

  print(f"The presentation contains {len(slides)} slides:")
  for i, slide in enumerate(slides):
    print(
        f"- Slide #{i + 1} contains" 
        f" {len(slide.get('pageElements'))} elements."
    )
except HttpError as err:
  print(err)
```

--------------------------------

### Create Slide using Google Slides API in Python

Source: https://developers.google.com/workspace/slides/api/guides/create-slide_hl=ru

This Python snippet shows how to create a slide in a Google Slides presentation using the Google Slides API. It involves setting up authentication, building the service object, and defining the request to create a slide with a specified layout. Error handling for HTTP requests is included.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def create_slide(presentation_id, page_id):
  """

```

--------------------------------

### Embed Linked Sheets Chart in Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/add-chart_hl=tr

This Python snippet embeds a Google Sheets chart into a specified slide in a Google Slides presentation. The chart is linked to the Google Sheet, allowing for updates. It utilizes the `batchUpdate` method of the Slides API. Dependencies include the `googleapiclient.errors.HttpError` and the Slides service object.

```python
from googleapiclient.errors import HttpError

def create_sheets_chart(presentation_id, page_id, spreadsheet_id, sheet_chart_id):
    try:
        slides_service = build('slides', 'v1', credentials=credentials)

        # Define the chart to be added to the presentation.
        requests = [
            {
                'createSheetsChart': {
                    'objectId': sheet_chart_id,
                    'spreadsheetId': spreadsheet_id,
                    'chartId': sheet_chart_id,
                    'linkingMode': 'LINKED',
                    'elementProperties': {
                        'pageObjectId': page_id,
                        'size': {
                            'height': {
                                'magnitude': 4000000,
                                'unit': 'EMU'
                            },
                            'width': {
                                'magnitude': 4000000,
                                'unit': 'EMU'
                            }
                        },
                        'transform': {
                            'scaleX': 1,
                            'scaleY': 1,
                            'translateX': 100000,
                            'translateY': 100000,
                            'unit': 'EMU',
                        },
                    },
                }
            }
        ]

        # Execute the request.
        body = {"requests": requests}
        response = (
            slides_service.presentations()
            .batchUpdate(presentationId=presentation_id, body=body)
            .execute()
        )
        print(f"Added a linked Sheets chart with ID: {sheet_chart_id}")
        return response
    except HttpError as error:
        print(f"An error occurred: {error}")
        return error


if __name__ == "__main__":
  # Put the presentation_id, Page_id of slides
  # spreadsheet_id and sheet_chart_id to be submitted.
  create_sheets_chart(
      "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4",
      "FIRSTSLIDE",
      "17eqFZl_WK4WVixX8PjvjfLD77DraoFwMDXeiHB3dvuM",
      "1107320627",
  )

```

--------------------------------

### Create textbox with text in Python

Source: https://developers.google.com/workspace/slides/api/guides/add-shape_hl=id

This Python example shows how to programmatically create a textbox and insert text into it within a Google Slides presentation. It uses the `google-api-python-client` library for interaction with the Slides API. The function requires the presentation ID and page ID, and handles authentication via `google.auth.default()`.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def create_textbox_with_text(presentation_id, page_id):
  """
  Creates the textbox with text, the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    service = build("slides", "v1", credentials=creds)
    # Create a new square textbox, using the supplied element ID.
    element_id = "MyTextBox_10"
    pt350 = {"magnitude": 350, "unit": "PT"}
    requests = [
        {
            "createShape": {
                "objectId": element_id,
                "shapeType": "TEXT_BOX",
                "elementProperties": {
                    "pageObjectId": page_id,
                    "size": {"height": pt350, "width": pt350},
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": 350,
                        "translateY": 100,
                        "unit": "PT",
                    },
                },
            }
        },
        # Insert text into the box, using the supplied element ID.
        {
            "insertText": {
                "objectId": element_id,
                "insertionIndex": 0,

```

--------------------------------

### Merge Images into Google Slides Presentation (Python)

Source: https://developers.google.com/workspace/slides/api/guides/merge_hl=hi

This Python snippet demonstrates how to duplicate a Google Slides presentation and replace shapes with images using the Slides API. It takes the template presentation ID, image URL, and customer name as input. The function utilizes the Drive API for duplication and the Slides API for batch updates, reporting the number of replacements made.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def image_merging(template_presentation_id, image_url, customer_name):
  """image_merging require template_presentation_id,
  image_url and customer_name
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    slides_service = build("slides", "v1", credentials=creds)
    drive_service = build("drive", "v3", credentials=creds)
    logo_url = image_url

    customer_graphic_url = image_url

    # Duplicate the template presentation using the Drive API.
    copy_title = customer_name + " presentation"
    drive_response = (
        drive_service.files()
        .copy(fileId=template_presentation_id, body={'name': copy_title})
        .execute()
    )
    presentation_copy_id = drive_response.get("id")

    # Create the image merge (replaceAllShapesWithImage) requests.
    requests = []
    requests.append(
        {
            "replaceAllShapesWithImage": {
                "imageUrl": logo_url,
                "replaceMethod": "CENTER_INSIDE",
                "containsText": {
                    "text": "{{company-logo}}",
                    "matchCase": True,
                },
            }
        }
    )
    requests.append(
        {
            "replaceAllShapesWithImage": {
                "imageUrl": customer_graphic_url,
                "replaceMethod": "CENTER_INSIDE",
                "containsText": {
                    "text": "{{customer-graphic}}",
                    "matchCase": True,
                },
            }
        }
    )

    # Execute the requests.
    body = {"requests": requests}
    response = (
        slides_service.presentations()
        .batchUpdate(presentationId=presentation_copy_id, body=body)
        .execute()
    )

    # Count the number of replacements made.
    num_replacements = 0

    for reply in response.get("replies"):
      # add below line

      if reply.get("occurrencesChanged") is not None:
        # end tag
        num_replacements += reply.get("replaceAllShapesWithImage").get(
            "occurrencesChanged"
        )

    print(f"Created merged presentation with ID:{presentation_copy_id}")
    print(f"Replaced {num_replacements} shapes with images")
  except HttpError as error:
    print(f"An error occurred: {error}")
    print("Images is not merged")
    return error

  return response


if __name__ == "__main__":
  # Put the template_presentation_id, image_url and customer_name

  image_merging(
      "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4",
      "https://www.google.com/images/branding/" "googlelogo/2x/googlelogo_color_272x92dp.png",
      "Fake Customer",
  )

```

--------------------------------

### Create Slide in Google Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/create-slide_hl=he

This Python snippet demonstrates how to create a new slide in a Google Slides presentation using the Google Slides API. It imports necessary libraries for authentication and API interaction. The function prepares a `batchUpdate` request to add a slide with a specific layout and logs the ID of the created slide.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


# TODO(developer) - Replace values(s) with your specific values.
# presentation_id = "YOUR_PRESENTATION_ID"
# page_id = "YOUR_PAGE_ID"  # Should be unique among all pages and page elements.

def create_slide(presentation_id, page_id):
    """
    Creates a new slide in a presentation.

    Args:
        presentation_id: The ID of the presentation.
        page_id: The object ID for the new slide.

    Returns:
        The result of the batch update.
    """
    creds, _ = google.auth.default(
        scopes="https://www.googleapis.com/auth/presentations"
    )

    # Build the service.
    service = build("slides", "v1", credentials=creds)

    # Define the new slide's properties.
    requests = [
        {
            "createSlide": {
                "objectId": page_id,
                "insertionIndex": "0",
                "slideLayoutReference": {
                    "predefinedLayout": "TITLE_AND_TWO_COLUMNS",
                },
            }
        }
    ]

    # Execute the request.
    try:
        body = {"requests": requests}
        response = (
            service.presentations()
            .batchUpdate(presentationId=presentation_id, body=body)
            .execute()
        )
        print(f"Created slide with ID: {response.get('replies')[0].get('createSlide').get('objectId')}")
        return response
    except HttpError as error:
        # Handle errors, like if the presentation_id or page_id is invalid.
        print(f"An API error occurred: {error}")
        return error

# Example usage:
# if __name__ == '__main__':
#     create_slide(presentation_id, page_id)

```

--------------------------------

### Create Slide using Python

Source: https://developers.google.com/workspace/slides/api/guides/create-slide

This Python snippet demonstrates how to create a new slide in a Google Slides presentation. It utilizes the Google API client library to make the request and handles potential HttpErrors. The function takes a presentation ID and a page ID as input and returns the API response or an error object.

```python
create_slide_response = response.get("replies")[0].get("createSlide")
print(f"Created slide with ID: {(create_slide_response.get('objectId'))}")
except HttpError as error:
    print(f"An error occurred: {error}")
    print("Slides not created")
    return error

return response

if __name__ == "__main__":
  # Put the presentation_id, Page_id of slides whose list needs
  # to be submitted.
  create_slide("12SQU9Ik-ShXecJoMtT-LlNwEPiFR7AadnxV2KiBXCnE", "My4ndpage")
```

--------------------------------

### Update Text Style in Google Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=ru

This Python code demonstrates how to update the text style within a Google Slides presentation using the Slides API. It defines a list of requests to modify specific ranges of text, applying styles like bold, italic, color, and font. It requires a valid 'shape_id' and assumes the 'service' object has been initialized.

```Python
requests = [
    {
        "updateTextStyle": {
            "objectId": shape_id,
            "textRange": {
                "type": "FIXED_RANGE",
                "startIndex": 0,
                "endIndex": 5,
            },
            "style": {"bold": True, "italic": True},
            "fields": "bold,italic",
        }
    },
    {
        "updateTextStyle": {
            "objectId": shape_id,
            "textRange": {
                "type": "FIXED_RANGE",
                "startIndex": 5,
                "endIndex": 10,
            },
            "style": {"foregroundColor": {"opaqueColor": {"rgbColor": {"red": 0.0, "green": 0.0, "blue": 1.0}}}},
            "fields": "foregroundColor",
        }
    },
    {
        "updateTextStyle": {
            "objectId": shape_id,
            "textRange": {
                "type": "FIXED_RANGE",
                "startIndex": 10,
                "endIndex": 15,
            },
            "style": {"fontFamily": "Times New Roman", "fontSize": {"magnitude": 14, "unit": "PT"}},
            "fields": "fontFamily,fontSize",
        }
    },
    {
        "updateTextStyle": {
            "objectId": shape_id,
            "textRange": {
                "type": "FIXED_RANGE",
                "startIndex": 15,
                "endIndex": 20,
            },
            "style": {"link": {"url": "http://www.example.com"}},
            "fields": "link",
        }
    }
]

# The actual execution of these requests would typically involve:
# try:
#     result = service.presentations().batchUpdate(presentationId=PRESENTATION_ID, body={'requests': requests}).execute()
#     print(f"{result.get('replies'')}")
# except Exception as e:
#     print(f"An error occurred: {e}")
```

--------------------------------

### Create Textbox with Text in Python

Source: https://developers.google.com/workspace/slides/api/guides/add-shape_hl=tr

This Python snippet uses the Google Slides API to create a new textbox on a specified slide and insert text into it. It requires the `google-api-python-client` library and appropriate authentication. The function takes the presentation ID and page ID as input and prints the object ID of the newly created textbox.

```python
from googleapiclient.errors import HttpError

def create_textbox_with_text(presentation_id, page_id):
    # The parent object is the page where the textbox will be inserted.
    # See https://developers.google.com/slides/samples/create_shape
    requests = [
        {
            "createShape": {
                "objectId": "MyTextBox_01",
                "shapeType": "TEXT_BOX",
                "elementProperties": {
                    "pageObjectId": page_id,
                    "size": {
                        "height": {
                            "magnitude": 350,
                            "unit": "PT"
                        },
                        "width": {
                            "magnitude": 350,
                            "unit": "PT"
                        }
                    },
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": 350,
                        "translateY": 100,
                        "unit": "PT"
                    }
                }
            }
        },
        {
            "insertText": {
                "objectId": "MyTextBox_01",
                "insertionIndex": 0,
                "text": "New Box Text Inserted!"
            }
        },
    ]

    # Execute the request.
    body = {"requests": requests}
    try:
        response = (
            service.presentations()
            .batchUpdate(presentationId=presentation_id, body=body)
            .execute()
        )
        create_shape_response = response.get("replies")[0].get("createShape")
        print(f"Created textbox with ID:{(create_shape_response.get('objectId'))}")
    except HttpError as error:
        print(f"An error occurred: {error}")

        return error

    return response


if __name__ == "__main__":
  # Put the presentation_id, Page_id of slides whose list needs
  # to be submitted.
  create_textbox_with_text(
      "12SQU9Ik-ShXecJoMtT-LlNwEPiFR7AadnxV2KiBXCnE", "Myfirstpage"
  )

```

--------------------------------

### Authenticate with Google Slides API (Python)

Source: https://developers.google.com/workspace/slides/api/quickstart/python_hl=ru

This snippet demonstrates how to authenticate with the Google Slides API using OAuth 2.0. It handles token storage and refresh for subsequent requests. Requires `credentials.json` and `token.json` files.

```python
import os

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow

# If modifying these scopes, delete the file token.json.
SCOPES = ["https://www.googleapis.com/auth/presentations.readonly"]


def main():
  """Shows basic usage of the Slides API.
  Prints the number of slides and elements in a sample presentation.
  """
  creds = None
  # The file token.json stores the user's access and refresh tokens, and is
  # created automatically when the authorization flow completes for the first
  # time.
  if os.path.exists("token.json"):
    creds = Credentials.from_authorized_user_file("token.json", SCOPES)
  # If there are no (valid) credentials available, let the user log in.
  if not creds or not creds.valid:
    if creds and creds.expired and creds.refresh_token:
      creds.refresh(Request())
    else:
      flow = InstalledAppFlow.from_client_secrets_file(
          "credentials.json", SCOPES)
      creds = flow.run_local_server(port=0)
    # Save the credentials for the next run
    with open("token.json", "w") as token:
      token.write(creds.to_json())
```

--------------------------------

### Create Textbox with Text - Python

Source: https://developers.google.com/workspace/slides/api/guides/add-shape_hl=pt-br

This Python snippet demonstrates how to create a textbox with specific text content using the Google Slides API. It defines the textbox's properties like size and position and inserts the provided text. It handles potential HTTP errors during the API call.

```python
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# ... (authentication and service setup omitted for brevity)

def create_textbox_with_text(presentation_id, page_id):
    """Create a textbox with text.

    Args:
        presentation_id: The ID of the presentation to update.
        page_id: The ID of the page to add the textbox to.
    """
    # Define the textbox properties
    requests = [
        {
            "createShape": {
                "objectId": "NewTextBox",
                "shapeType": "TEXT_BOX",
                "elementProperties": {
                    "pageObjectId": page_id,
                    "size": {
                        "height": {
                            "magnitude": 350,
                            "unit": "PT"
                        },
                        "width": {
                            "magnitude": 350,
                            "unit": "PT"
                        }
                    },
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": 350,
                        "translateY": 100,
                        "unit": "PT"
                    }
                }
            }
        },
        {
            "insertText": {
                "objectId": "NewTextBox",
                "insertionIndex": 0,
                "text": "New Box Text Inserted!"
            }
        },
    ]

    # Execute the request.
    body = {"requests": requests}
    try:
        response = (
            service.presentations()
            .batchUpdate(presentationId=presentation_id, body=body)
            .execute()
        )
        create_shape_response = response.get("replies")[0].get("createShape")
        print(f"Created textbox with ID:{(create_shape_response.get('objectId'))}")
    except HttpError as error:
        print(f"An error occurred: {error}")
        return error

    return response


if __name__ == "__main__":
  # Put the presentation_id, Page_id of slides whose list needs
  # to be submitted.
  create_textbox_with_text(
      "12SQU9Ik-ShXecJoMtT-LlNwEPiFR7AadnxV2KiBXCnE", "Myfirstpage"
  )

```

--------------------------------

### Update Text Style in Google Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=id

This Python snippet demonstrates how to update text styles in a Google Slides presentation. It uses the Google Slides API to apply bold, italic, change font family and size, and add hyperlinks to specific text ranges within a shape. It requires pre-authorized user credentials.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def text_style_update(presentation_id, shape_id):
  """
  create_sheets_chart the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    service = build("slides", "v1", credentials=creds)
    # Update the text style so that the first 5 characters are bolded
    # and italicized, the next 5 are displayed in blue 14 pt Times
    # New Roman font, and the next 5 are hyperlinked.
    requests = [
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 0,
                    "endIndex": 5,
                },
                "style": {"bold": True, "italic": True},
                "fields": "bold,italic",
            }
        },
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 5,
                    "endIndex": 10,
                },
                "style": {
                    "fontFamily": "Times New Roman",
                    "fontSize": {"magnitude": 14, "unit": "PT"},
                    "foregroundColor": {
                        "opaqueColor": {
                            "rgbColor": {
                                "blue": 1.0,
                                "green": 0.0,
                                "red": 0.0,
                            }
                        }
                    },
                },
                "fields": "foregroundColor,fontFamily,fontSize",
            }
        },
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 10,
                    "endIndex": 15,
                },
                "style": {"link": {"url": "www.example.com"}},
                "fields": "link",
            }
        },
    ]

    # Execute the requests.
    body = {"requests": requests}
    response = (
        service.presentations()

```

--------------------------------

### Refresh Sheets Chart in Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/add-chart_hl=hi

Refreshes a linked Google Sheets chart in a presentation using the Google Slides API with Python. This example utilizes google-auth and googleapiclient to authenticate and build the Slides service. It executes a batch update request to refresh the chart and includes basic error handling.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def refresh_sheets_chart(presentation_id, presentation_chart_id):
  """
  refresh_sheets_chart the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    slides_service = build("slides", "v1", credentials=creds)
    # Refresh an existing linked Sheets chart embedded in a presentation.
    requests = [{"refreshSheetsChart": {"objectId": presentation_chart_id}}]

    # Execute the request.
    body = {"requests": requests}
    response = (
        slides_service.presentations()
        .batchUpdate(presentationId=presentation_id, body=body)
        .execute()
    )
    print(f"Refreshed a linked Sheets chart with ID:{presentation_chart_id}")
    return response
  except HttpError as error:
    print(f"An error occurred: {error}")
    return error


if __name__ == "__main__":
  # Put the presentation_id, presentation_chart_id
  # to be submitted.
  refresh_sheets_chart(
      "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4", "1107320627"
  )

```

--------------------------------

### Replace Text in Google Slides Presentation (Python)

Source: https://developers.google.com/workspace/slides/api/guides/merge_hl=de

This Python snippet shows how to use the Google Slides API to perform text merging. It reads data from a Google Sheet and then iterates through each row to create a copy of a template presentation. For each copy, it replaces placeholders like '{{customer-name}}', '{{case-description}}', and '{{total-portfolio}}' with the corresponding data from the sheet. It utilizes the googleapiclient library for Sheets, Slides, and Drive APIs.

```python
requests = [
{
"replaceAllText": {
"containsText": {
"text": "{{customer-name}}",
"matchCase": True,
},
"replaceText": customer_name,
}
},
{
"replaceAllText": {
"containsText": {
"text": "{{case-description}}",
"matchCase": True,
},
"replaceText": case_description,
}
},
{
"replaceAllText": {
"containsText": {
"text": "{{total-portfolio}}",
"matchCase": True,
},
"replaceText": total_portfolio,
}
},
]

# Execute the requests for this presentation.
body = {"requests": requests}
response =
service.presentations()
.batchUpdate(presentationId=presentation_copy_id, body=body)
.execute()

# Count the total number of replacements made.
num_replacements = 0
for reply in response.get("replies"):
if reply.get("occurrencesChanged") is not None:
num_replacements += reply.get("replaceAllText").get("occurrencesChanged")
print("Created presentation for "
 f"{customer_name} with ID: {presentation_copy_id}"
)
print(f"Replaced {num_replacements} text instances")

```

--------------------------------

### Create Slide using Slides API (Python)

Source: https://developers.google.com/workspace/slides/api/guides/create-slide_hl=id

This Python snippet shows how to create a new slide in a Google Slides presentation. It utilizes the `google-auth` library for authentication and `googleapis` for interacting with the Slides API. The code constructs a `batchUpdate` request to add a slide with a specified layout and prints the ID of the newly created slide.

```python
import google.auth

```

--------------------------------

### Update Text Style in Google Slides using Python

Source: https://developers.google.com/workspace/slides/api/guides/styling

This Python code snippet demonstrates how to update the text style of a specific shape within a Google Slides presentation. It allows for modifications to font color, family, size, and the application of hyperlinks. The function constructs a batch update request body and executes it using the Slides API, handling potential HTTP errors.

```python
def update_text_style(service, presentation_id, shape_id):
    """Updates the text style for a given shape.

    Args:
        service: Authorized Google Slides API service instance.
        presentation_id: The ID of the presentation to update.
        shape_id: The ID of the shape to update.

    Returns:
        The batch update response.
    """
    requests = [
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "ALL_TEXT",
                    "allColumns": True
                },
                "style": {
                    "foregroundColor": {
                        "alpha": 1.0,
                        "red": 0.5,
                        "green": 0.2,
                        "blue": 0.3
                    },
                    "fontFamily": "Arial",
                    "fontSize": {
                        "magnitude": 12,
                        "unit": "PT"
                    }
                },
                "fields": "foregroundColor,fontFamily,fontSize"
            }
        },
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 10,
                    "endIndex": 15
                },
                "style": {"link": {"url": "www.example.com"}},
                "fields": "link"
            }
        }
    ]

    # Execute the requests.
    body = {"requests": requests}
    response = (
        service.presentations()
        .batchUpdate(presentationId=presentation_id, body=body)
        .execute()
    )
    print(f"Updated the text style for shape with ID: {shape_id}")

    return response
except HttpError as error:
    print(f'An error occurred: {error}')
```

--------------------------------

### Update Text Style in Google Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=he

This Python snippet updates the text style of a specified shape in a Google Slides presentation. It shows how to apply bold, italic formatting, change font properties (family, size, color), and add hyperlinks to text segments. It uses the googleapiclient library and the batchUpdate method for modifications.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def text_style_update(presentation_id, shape_id):
  """
  create_sheets_chart the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    service = build("slides", "v1", credentials=creds)
    # Update the text style so that the first 5 characters are bolded
    # and italicized, the next 5 are displayed in blue 14 pt Times
    # New Roman font, and the next 5 are hyperlinked.
    requests = [
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 0,
                    "endIndex": 5,
                },
                "style": {"bold": True, "italic": True},
                "fields": "bold,italic",
            }
        },
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 5,
                    "endIndex": 10,
                },
                "style": {
                    "fontFamily": "Times New Roman",
                    "fontSize": {"magnitude": 14, "unit": "PT"},
                    "foregroundColor": {
                        "opaqueColor": {
                            "rgbColor": {
                                "blue": 1.0,
                                "green": 0.0,
                                "red": 0.0,
                            }
                        }
                    },
                },
                "fields": "foregroundColor,fontFamily,fontSize",
            }
        },
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 10,
                    "endIndex": 15,
                },
                "style": {"link": {"url": "www.example.com"}},
                "fields": "link",
            }
        },
    ]

    # Execute the requests.
    body = {"requests": requests}
    response = (
        service.presentations()
        .batchUpdate(presentationId=presentation_id, body=body)
        .execute()
    )
    print(f"Updated the text style for shape with ID:{shape_id}")

    return response

```

--------------------------------

### Create Linked Sheets Chart in Google Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/add-chart_hl=ar

Embeds a Google Sheets chart into a Google Slides presentation using the Python client library. The chart is linked to its source spreadsheet, allowing for updates. This function requires pre-authorized user credentials and the Slides API to be enabled.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def create_sheets_chart(
    presentation_id, page_id, spreadsheet_id, sheet_chart_id
):
  """
  create_sheets_chart the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    slides_service = build("slides", "v1", credentials=creds)
    # Embed a Sheets chart (indicated by the spreadsheet_id and
    # sheet_chart_id) onto a page in the presentation.
    # Setting the linking mode as "LINKED" allows the
    # chart to be refreshed if the Sheets version is updated.

    emu4m = {"magnitude": 4000000, "unit": "EMU"}

    presentation_chart_id = "MyEmbeddedChart"
    requests = [
        {
            "createSheetsChart": {
                "objectId": presentation_chart_id,
                "spreadsheetId": spreadsheet_id,
                "chartId": sheet_chart_id,
                "linkingMode": "LINKED",
                "elementProperties": {
                    "pageObjectId": page_id,
                    "size": {"height": emu4m, "width": emu4m},
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,

```

--------------------------------

### Create Textbox with Text in Google Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/add-shape_hl=pl

This Python code snippet demonstrates how to create a textbox and insert text into it within a Google Slides presentation. It utilizes the Google Slides API for batch updates. Ensure you have authenticated credentials and the presentation and page IDs.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def create_textbox_with_text(presentation_id, page_id):
  """
  Creates the textbox with text, the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    service = build("slides", "v1", credentials=creds)
    # Create a new square textbox, using the supplied element ID.
    element_id = "MyTextBox_10"
    pt350 = {"magnitude": 350, "unit": "PT"}
    requests = [
        {
            "createShape": {
                "objectId": element_id,
                "shapeType": "TEXT_BOX",
                "elementProperties": {
                    "pageObjectId": page_id,
                    "size": {"height": pt350, "width": pt350},
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": 350,
                        "translateY": 100,
                        "unit": "PT",
                    },
                },
            }
        },
        # Insert text into the box, using the supplied element ID.
        {
            "insertText": {

```

--------------------------------

### Create Image in Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/add-image_hl=bn

This Python snippet creates an image in a specified Google Slides presentation and page. It utilizes the `google-api-python-client` library and requires user authentication. The function accepts the presentation ID and page ID, then constructs and executes a batch update request to add the image, printing the object ID of the created image.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def create_image(presentation_id, page_id):
  """
  Creates images the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """

  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    service = build("slides", "v1", credentials=creds)
    # pylint: disable = invalid-name
    IMAGE_URL = (
        "https://www.google.com/images/branding/"
          "googlelogo/2x/googlelogo_color_272x92dp.png"
    )
    # pylint: disable=invalid-name
    requests = []
    image_id = "MyImage_11"
    emu4M = {"magnitude": 4000000, "unit": "EMU"}
    requests.append(
        {
            "createImage": {
                "objectId": image_id,
                "url": IMAGE_URL,
                "elementProperties": {
                    "pageObjectId": page_id,
                    "size": {"height": emu4M, "width": emu4M},
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": 100000,
                        "translateY": 100000,
                        "unit": "EMU",
                    },
                },
            }
        }
    )

    # Execute the request.
    body = {"requests": requests}
    response = (
        service.presentations()
        .batchUpdate(presentationId=presentation_id, body=body)
        .execute()
    )
    create_image_response = response.get("replies")[0].get("createImage")
    print(f"Created image with ID: {(create_image_response.get('objectId'))}")

    return response
  except HttpError as error:
    print(f"An error occurred: {error}")
    print("Images not created")
    return error


if __name__ == "__main__":
  # Put the presentation_id, Page_id of slides whose list needs
  # to be submitted.
  create_image("12SQU9Ik-ShXecJoMtT-LlNwEPiFR7AadnxV2KiBXCnE", "My2ndpage")

```

--------------------------------

### Create Linked Sheets Chart - Python

Source: https://developers.google.com/workspace/slides/api/guides/add-chart_hl=zh-tw

Creates and embeds a Google Sheets chart into a Google Slides presentation page using Python. The chart is configured with 'LINKED' mode to enable automatic updates from its source. This snippet requires `presentation_id`, `page_id`, `spreadsheet_id`, and `sheet_chart_id`.

```python
def create_sheets_chart(
    presentation_id, page_id, spreadsheet_id, sheet_chart_id
):
  """
  create_sheets_chart the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    slides_service = build("slides", "v1", credentials=creds)
    # Embed a Sheets chart (indicated by the spreadsheet_id and
    # sheet_chart_id) onto a page in the presentation.
    # Setting the linking mode as "LINKED" allows the
    # chart to be refreshed if the Sheets version is updated.

    emu4m = {"magnitude": 4000000, "unit": "EMU"}

    presentation_chart_id = "MyEmbeddedChart"
    requests = [
        {
            "createSheetsChart": {
                "objectId": presentation_chart_id,
                "spreadsheetId": spreadsheet_id,
                "chartId": sheet_chart_id,
                "linkingMode": "LINKED",
                "elementProperties": {
                    "pageObjectId": page_id,
                    "size": {"height": emu4m, "width": emu4m},
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": 100000,
                        "translateY": 100000,
                        "unit": "EMU",
                    },
                },
            }
        }
    ]

    # Execute the request.
    body = {"requests": requests}

```

--------------------------------

### Create and Refresh Google Sheets Charts in Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/add-chart_hl=bn

এই পাইথন উদাহরণটি দেখায় কিভাবে Google Sheets থেকে একটি চার্ট তৈরি করতে হয় এবং সেটিকে Google Slides প্রেজেন্টেশনে যোগ করতে হয়। এটি ডেটা আমদানি এবং চার্ট রিফ্রেশ করার পদ্ধতিগুলিও কভার করে।

```python
# Example Python code for creating and refreshing charts would go here.
# This would involve using Google Slides API and Google Sheets API.
# Key steps include:
# 1. Creating a chart in Google Sheets.
# 2. Getting the chart ID using Sheets API.
# 3. Using CreateSheetsChartRequest to add it to a slide.
# 4. Using RefreshSheetsChartRequest to sync with source data.

print("Python code snippet for chart management in Google Slides API.")
```

--------------------------------

### batchUpdate Method (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=ru

Demonstrates how to use the batchUpdate method in the Google Slides API with Python to update text styles within a presentation. It shows how to send a request to modify the text formatting of a specific shape.

```APIDOC
## POST /v1/presentations/{presentationId}:batchUpdate

### Description
Updates the presentation, applying a list of updates. Each update is a separate request, and they are applied in order.

### Method
POST

### Endpoint
/v1/presentations/{presentationId}:batchUpdate

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to update.

#### Query Parameters
None

#### Request Body
- **requests** (array of objects) - Required - A list of requests to apply to the presentation.

### Request Example
```json
{
  "requests": [
    {
      "updateTextStyle": {
        "objectId": "YOUR_SHAPE_ID",
        "textRange": {
          "type": "ALL_TEXT"
        },
        "style": {
          "bold": true,
          "italic": true
        },
        "fields": "bold,italic"
      }
    }
  ]
}
```

### Response
#### Success Response (200)
- **presentationId** (string) - The ID of the presentation.
- **replies** (array of objects) - A list of replies to the requests.

#### Response Example
```json
{
  "presentationId": "YOUR_PRESENTATION_ID",
  "replies": [
    {
      "updateTextStyle": {
        "objectId": "YOUR_SHAPE_ID"
      }
    }
  ]
}
```
```

--------------------------------

### Create Textbox with Text (Python)

Source: https://developers.google.com/workspace/slides/api/guides/add-shape_hl=bn

This snippet demonstrates how to create a new textbox and insert text into it using the Google Slides API in Python.

```APIDOC
## POST /v1/presentations/{presentationId}:batchUpdate

### Description
Creates a new textbox with specified properties and inserts text into it within a Google Slides presentation.

### Method
POST

### Endpoint
`https://slides.googleapis.com/v1/presentations/{presentationId}:batchUpdate`

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to update.

#### Query Parameters
None

#### Request Body
- **requests** (array) - Required - A list of requests to perform on the presentation. This includes creating a shape (textbox) and inserting text into it.
  - **createShape** (object) - Properties for creating a new shape.
    - **objectId** (string) - Required - The ID of the new shape. Must be unique within the presentation.
    - **shapeType** (string) - Required - The type of shape to create. Use 'TEXT_BOX' for a textbox.
    - **elementProperties** (object) - Properties of the element.
      - **pageObjectId** (string) - Required - The page on which to create the shape.
      - **size** (object) - The size of the shape.
        - **height** (object) - The height of the shape.
          - **magnitude** (number) - Required - The magnitude of the height.
          - **unit** (string) - Required - The unit of the height (e.g., 'PT').
        - **width** (object) - The width of the shape.
          - **magnitude** (number) - Required - The magnitude of the width.
          - **unit** (string) - Required - The unit of the width (e.g., 'PT').
      - **transform** (object) - The transform of the shape.
        - **scaleX** (number) - The X scale of the transform.
        - **scaleY** (number) - The Y scale of the transform.
        - **translateX** (number) - The X translation of the transform.
        - **translateY** (number) - The Y translation of the transform.
        - **unit** (string) - Required - The unit of the transform (e.g., 'PT').
  - **insertText** (object) - Properties for inserting text.
    - **objectId** (string) - Required - The ID of the object to insert text into.
    - **insertionIndex** (integer) - Required - The index at which to insert the text.
    - **text** (string) - Required - The text to insert.

### Request Example
```json
{
  "requests": [
    {
      "createShape": {
        "objectId": "MyTextBox_10",
        "shapeType": "TEXT_BOX",
        "elementProperties": {
          "pageObjectId": "pageId",
          "size": {
            "height": {"magnitude": 350, "unit": "PT"},
            "width": {"magnitude": 350, "unit": "PT"}
          },
          "transform": {
            "scaleX": 1,
            "scaleY": 1,
            "translateX": 350,
            "translateY": 100,
            "unit": "PT"
          }
        }
      }
    },
    {
      "insertText": {
        "objectId": "MyTextBox_10",
        "insertionIndex": 0,
        "text": "New Box Text Inserted!"
      }
    }
  ]
}
```

### Response
#### Success Response (200)
- **replies** (array) - A list of replies for each request.
  - **createShape** (object) - The result of the createShape request.
    - **objectId** (string) - The ID of the created shape.

#### Response Example
```json
{
  "replies": [
    {
      "createShape": {
        "objectId": "MyTextBoxxxx_01"
      }
    }
  ]
}
```
```

--------------------------------

### Duplicate Presentation using Drive API (Python)

Source: https://developers.google.com/workspace/slides/api/guides/merge

Duplicates an existing presentation using its ID via the Google Drive API. It creates a new presentation with a specified title, returning the ID of the newly created copy.

```python
copy_title = customer_name + " presentation"
drive_response = (
    drive_service.files()
    .copy(fileId=template_presentation_id, body={"name": copy_title})
    .execute()
)
presentation_copy_id = drive_response.get("id")
```

--------------------------------

### Replace shapes with image in Google Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/merge

This Python snippet shows how to perform image merging in Google Slides using the Slides API. It requires the presentation ID, image URL, and customer name as input. The function loads default user credentials and interacts with the Slides API to replace shapes. Error handling for HTTP requests is included.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def image_merging(template_presentation_id, image_url, customer_name):
  """image_merging require template_presentation_id,
  image_url and customer_name
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
```

--------------------------------

### Create Textbox with Text (Python)

Source: https://developers.google.com/workspace/slides/api/guides/add-shape_hl=es-419

This snippet demonstrates how to create a textbox and insert text into it using the Google Slides API in Python.

```APIDOC
## POST /batchUpdate

### Description
Creates a new textbox and inserts text into it on a Google Slides presentation.

### Method
POST

### Endpoint
`https://slides.googleapis.com/v1/presentations/{presentationId}:batchUpdate`

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to update.

#### Query Parameters
None

#### Request Body
- **requests** (array) - Required - A list of requests to perform.
  - **createShape** (object) - Defines the properties of the shape to create.
    - **object_id_prop** (string) - Required - The ID of the object to create.
    - **shape_type** (string) - Required - The type of shape to create (e.g., 'TEXT_BOX').
    - **element_properties** (object) - Properties of the element.
      - **page_object_id** (string) - Required - The ID of the page where the element will be created.
      - **size** (object) - The size of the element.
        - **height** (object) - The height of the element.
          - **magnitude** (number) - Required - The magnitude of the height.
          - **unit** (string) - Required - The unit of the height (e.g., 'PT').
        - **width** (object) - The width of the element.
          - **magnitude** (number) - Required - The magnitude of the width.
          - **unit** (string) - Required - The unit of the width (e.g., 'PT').
      - **transform** (object) - The transformation of the element.
        - **scale_x** (number) - Required - The scale factor along the x-axis.
        - **scale_y** (number) - Required - The scale factor along the y-axis.
        - **translate_x** (number) - Required - The translation distance along the x-axis.
        - **translate_y** (number) - Required - The translation distance along the y-axis.
        - **unit** (string) - Required - The unit of translation (e.g., 'PT').
  - **insertText** (object) - Defines the text to insert.
    - **object_id_prop** (string) - Required - The ID of the object to insert text into.
    - **insertion_index** (integer) - Required - The index at which to insert the text.
    - **text** (string) - Required - The text to insert.

### Request Example
```json
{
  "requests": [
    {
      "createShape": {
        "object_id_prop": "MyTextBox_01",
        "shape_type": "TEXT_BOX",
        "element_properties": {
          "page_object_id": "page_id",
          "size": {
            "height": {"magnitude": 350, "unit": "PT"},
            "width": {"magnitude": 350, "unit": "PT"}
          },
          "transform": {
            "scale_x": 1, "scale_y": 1, "translate_x": 350, "translate_y": 100, "unit": "PT"
          }
        }
      }
    },
    {
      "insertText": {
        "object_id_prop": "MyTextBox_01",
        "insertion_index": 0,
        "text": "New Box Text Inserted!"
      }
    }
  ]
}
```

### Response
#### Success Response (200)
- **replies** (array) - A list of replies corresponding to the requests.
  - **createShape** (object) - Information about the created shape.
    - **objectId** (string) - The ID of the created shape.

#### Response Example
```json
{
  "replies": [
    {
      "createShape": {
        "objectId": "MyTextBox_01"
      }
    }
  ]
}
```
```

--------------------------------

### Copy Presentation and Get ID (Python)

Source: https://developers.google.com/workspace/slides/api/guides/presentations_hl=ru

This Python snippet demonstrates how to copy a Google Slides presentation using the Drive API service. It takes the presentation ID and a body object as input, executes the copy operation, and retrieves the ID of the newly created presentation copy. It also includes error handling for HTTP errors during the process.

```Python
drive_service.files().copy(fileId=presentation_id, body=body).execute()
presentation_copy_id = drive_response.get("id")
except HttpError as error:
    print(f"An error occurred: {error}")
    print("Presentations  not copied")
    return error

return presentation_copy_id
```

--------------------------------

### Python: Refresh Sheets Chart in Presentation

Source: https://developers.google.com/workspace/slides/api/guides/add-chart_hl=ru

This Python snippet demonstrates how to refresh a linked Google Sheets chart embedded within a Google Slides presentation. It utilizes the `batchUpdate` method of the Slides API and handles potential `HttpError` exceptions. The function requires the presentation ID and the chart ID as input.

```python
def refresh_sheets_chart(presentation_id, presentation_chart_id):
    body = {
        "requests": [
            {
                "refresh_sheets_chart": {
                    "presentation_chart_id": presentation_chart_id
                }
            }
        ]
    }
    try:
        response = service.presentations().batchUpdate(
            presentationId=presentation_id, body=body).execute()
        print(f"Refreshed a linked Sheets chart with ID: {presentation_chart_id}")
        return response
    except HttpError as error:
        print(f"An error occurred: {error}")
        return error


if __name__ == "__main__":
  # Put the presentation_id, presentation_chart_id
  # to be submitted.
  refresh_sheets_chart(
      "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4", "1107320627"
  )
```

--------------------------------

### Retrieve Spreadsheet Values using Google Sheets API

Source: https://developers.google.com/workspace/slides/api/guides/merge

Fetches values from a specified spreadsheet using the Google Sheets API. Requires a service object for the Sheets API, the spreadsheet ID, and the range notation. Returns a response object containing the spreadsheet values.

```python
sheets_response = sheets_service.get_spreadsheet_values(
  data_spreadsheet_id,
  data_range_notation
)
values = sheets_response.values
```

--------------------------------

### Membuat Kotak Teks dengan Teks di Python - Slides API

Source: https://developers.google.com/workspace/slides/api/guides/add-shape_hl=id

Membuat kotak teks baru dan menyisipkan teks ke dalamnya pada slide yang ditentukan menggunakan Google Slides API. Contoh ini menunjukkan penanganan kesalahan dan penggunaan respons API untuk mendapatkan ID objek yang baru dibuat. Membutuhkan pustaka klien Google API Python.

```Python
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def create_textbox_with_text(presentation_id, page_id):
    """Creates a textbox with text in a presentation.

    Args:
        presentation_id: The ID of the presentation to update.
        page_id: The page ID to add the textbox to.

    Returns:
        An HttpError or the response from the batchUpdate method.
    """
    # The text to put in the box.
    text_to_insert = "New Box Text Inserted!"

    requests = [
        {
            "createShape": {
                "objectId": "MyTextBox_01",
                "shapeType": "TEXT_BOX",
                "elementProperties": {
                    "pageObjectId": page_id,
                    "size": {
                        "height": {
                            "magnitude": 350,
                            "unit": "PT"
                        },
                        "width": {
                            "magnitude": 350,
                            "unit": "PT"
                        }
                    },
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": 350,
                        "translateY": 100,
                        "unit": "PT"
                    }
                }
            }
        },
        {
            "insertText": {
                "objectId": "MyTextBox_01",
                "insertionIndex": 0,
                "text": text_to_insert
            }
        },
    ]

    # Execute the request.
    body = {"requests": requests}
    try:
        response = (
            service.presentations()
            .batchUpdate(presentationId=presentation_id, body=body)
            .execute()
        )
        create_shape_response = response.get("replies")[0].get("createShape")
        print(f"Created textbox with ID:{(create_shape_response.get('objectId'))}")
    except HttpError as error:
        print(f"An error occurred: {error}")
        return error

    return response


if __name__ == "__main__":
  # Put the presentation_id, Page_id of slides whose list needs
  # to be submitted.
  create_textbox_with_text(
      "12SQU9Ik-ShXecJoMtT-LlNwEPiFR7AadnxV2KiBXCnE", "Myfirstpage"
  )
```

--------------------------------

### Create Linked Sheets Chart in Google Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/add-chart_hl=ru

This Python snippet provides a function to create a linked chart from a Google Sheet in Google Slides. It requires authentication using Google credentials and the `google-api-python-client` library. The function takes presentation ID, page ID, spreadsheet ID, and the sheet chart ID as input.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def create_sheets_chart(
    presentation_id, page_id, spreadsheet_id, sheet_chart_id
):
  """
  create_sheets_chart the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/
  for guides on implementing OAuth2 for the application.
  """

```

--------------------------------

### Create Textbox and Insert Text in Google Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/add-shape_hl=ar

This Python snippet demonstrates how to create a textbox and insert text into it within a Google Slides presentation using the Slides API. It requires the `google-api-python-client` library. The function takes `presentation_id` and `page_id` as input and returns the API response or an error.

```python
from googleapiclient.errors import HttpError

def create_textbox_with_text(presentation_id, page_id):
    """Creates a textbox with text in a presentation.

    Args:
        presentation_id: The ID of the presentation to update.
        page_id: The ID of the page to add the textbox to.

    Returns:
        The API response or an HttpError.
    """
    try:
        body = {"requests": requests}
        response = (
            service.presentations()
            .batchUpdate(presentationId=presentation_id, body=body)
            .execute()
        )
        create_shape_response = response.get("replies")[0].get("createShape")
        print(f"Created textbox with ID:{(create_shape_response.get('objectId'))}")
    except HttpError as error:
        print(f"An error occurred: {error}")

        return error

    return response


if __name__ == "__main__":
  # Put the presentation_id, Page_id of slides whose list needs
  # to be submitted.
  create_textbox_with_text(
      "12SQU9Ik-ShXecJoMtT-LlNwEPiFR7AadnxV2KiBXCnE", "Myfirstpage"
  )
```

--------------------------------

### Update Text Style in Google Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=ko

This Python snippet demonstrates how to update text styles within a Google Slides presentation using the Google Slides API client library. It defines a function `text_style_update` that takes a presentation ID and shape ID as input. The code constructs a list of requests to modify bold, italic, font properties, and hyperlinks for specific text ranges.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def text_style_update(presentation_id, shape_id):
  """
  create_sheets_chart the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    service = build("slides", "v1", credentials=creds)
    # Update the text style so that the first 5 characters are bolded
    # and italicized, the next 5 are displayed in blue 14 pt Times
    # New Roman font, and the next 5 are hyperlinked.
    requests = [
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 0,
                    "endIndex": 5,
                },
                "style": {"bold": True, "italic": True},
                "fields": "bold,italic",
            }
        },
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 5,
                    "endIndex": 10,
                },
                "style": {
                    "fontFamily": "Times New Roman",
                    "fontSize": {"magnitude": 14, "unit": "PT"},
                    "foregroundColor": {
                        "opaqueColor": {
                            "rgbColor": {
                                "blue": 1.0,
                                "green": 0.0,
                                "red": 0.0,
                            }
                        }
                    },
                },
                "fields": "foregroundColor,fontFamily,fontSize",
            }
        },
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 10,
                    "endIndex": 15,
                },
                "style": {"link": {"url": "www.example.com"}},
                "fields": "link",
            }
        },
    ]

    # Execute the requests.
    body = {"requests": requests}
    response = (
        service.presentations()
        .batchUpdate(presentationId=presentation_id, body=body)
        .execute()
    )
    print(f"Updated the text style for shape with ID:{shape_id}")

    return response
  except HttpError as error:
    print(f"An error occurred: {error}")
    return error


if __name__ == "__main__":
  # Put the presentation_id, shape_id of slides
  # to be submitted.
  text_style_update(
      "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4", "MyTextBox_9"
  )

```

--------------------------------

### Embed Linked Sheets Chart using Python

Source: https://developers.google.com/workspace/slides/api/guides/add-chart_hl=zh-cn

This Python snippet demonstrates how to embed a Google Sheets chart into a Google Slides presentation. It uses the `batchUpdate` method to create a linked chart, allowing it to be refreshed if the source Sheet is updated. It also includes basic error handling for HTTP requests.

```python
response = (
        slides_service.presentations()
        .batchUpdate(presentationId=presentation_id, body=body)
        .execute()
    )
    print(f"Added a linked Sheets chart with ID: {presentation_chart_id}")
    return response
  except HttpError as error:
    print(f"An error occurred: {error}")
    return error

if __name__ == "__main__":
  # Put the presentation_id, Page_id of slides
  # spreadsheet_id and sheet_chart_id to be submitted.
  create_sheets_chart(
      "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4",
      "FIRSTSLIDE",
      "17eqFZl_WK4WVixX8PjvjfLD77DraoFwMDXeiHB3dvuM",
      "1107320627",
  )
```
```

--------------------------------

### Authenticate and Build Slides API Service (Python)

Source: https://developers.google.com/workspace/slides/api/quickstart/python_hl=ru

This snippet shows how to authenticate with Google APIs using OAuth 2.0 credentials and build a service object for the Slides API. It handles loading existing tokens from 'token.json' or initiating the authorization flow if no valid tokens are found. It requires the 'google-auth-oauthlib' and 'google-api-python-client' libraries.

```python
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
import os

# If modifying these scopes, delete the file token.json.
SCOPES = ["https://www.googleapis.com/auth/presentations.readonly"]

# The ID of a sample presentation.
PRESENTATION_ID = "1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc"

def main():
  """Shows basic usage of the Slides API.
  Prints the number of slides and elements in a sample presentation.
  """
  creds = None
  # The file token.json stores the user's access and refresh tokens, and is
  # created automatically when the authorization flow completes for the first
  # time.
  if os.path.exists("token.json"):
    creds = Credentials.from_authorized_user_file("token.json", SCOPES)
  # If there are no (valid) credentials available, let the user log in.
  if not creds or not creds.valid:
    if creds and creds.expired and creds.refresh_token:
      creds.refresh(Request())
    # else:
    #   flow = InstalledAppFlow.from_client_secrets_file(
    #       'credentials.json', SCOPES)
    #   creds = flow.run_local_server(port=0)
    # # Save the credentials for the next run
    # with open('token.json', 'w') as token:
    #   token.write(creds.to_json())

  try:
    service = build('slides', 'v1', credentials=creds)

    # Call the Slides API
    presentation = service.presentations().get(
        presentationId=PRESENTATION_ID).execute()
    slides = presentation.get('slides')
    print(f"{len(slides)} slides:")
    for i, slide in enumerate(slides):
      print(f"- {slide.get('pageTitle')}")
  except HttpError as error:
    print(f"An error occurred: {error}")
    service = None

if __name__ == '__main__'_:
  main()

```

--------------------------------

### Create Text Replacement Requests for Google Slides API

Source: https://developers.google.com/workspace/slides/api/guides/merge

This snippet demonstrates how to construct requests to replace specific text within a Google Slides presentation. It defines an array of 'replace_all_text' requests, each targeting a placeholder text and providing the replacement value. This is useful for templating presentations with dynamic data.

```python
presentation_copy_id = drive_response.id

# Create the text merge (replace_all_text) requests for this presentation.
requests = [] << {
    "replace_all_text": {
      "contains_text": {
        "text":       '{{customer-name}}',
        "match_case": true
      },
      "replace_text": customer_name
    }
} << {
    "replace_all_text": {
      "contains_text": {
        "text":       '{{case-description}}',
        "match_case": true
      },
      "replace_text": case_description
    }
} << {
    "replace_all_text": {
      "contains_text": {
        "text":       '{{total-portfolio}}',
        "match_case": true
      },
      "replace_text": total_portfolio
    }
}
```

--------------------------------

### Update Text Style in Google Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=pt-br

This Python script demonstrates updating text styles in a Google Slides presentation using the Slides API. It authenticates using application default credentials and constructs a list of requests to modify text formatting, including making text bold, italic, changing font properties, and adding hyperlinks. This code requires the google-api-python-client library.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def text_style_update(presentation_id, shape_id):
  """
  create_sheets_chart the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    service = build("slides", "v1", credentials=creds)
    # Update the text style so that the first 5 characters are bolded
    # and italicized, the next 5 are displayed in blue 14 pt Times
    # New Roman font, and the next 5 are hyperlinked.
    requests = [
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 0,
                    "endIndex": 5,
                },
                "style": {"bold": True, "italic": True},
                "fields": "bold,italic",
            }
        },
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 5,
                    "endIndex": 10,
                },
                "style": {
                    "fontFamily": "Times New Roman",
                    "fontSize": {"magnitude": 14, "unit": "PT"},
                    "foregroundColor": {
                        "opaqueColor": {
                            "rgbColor": {
                                "blue": 1.0,
                                "green": 0.0,
                                "red": 0.0,
                            }
                        }
                    },
                },
                "fields": "foregroundColor,fontFamily,fontSize",
            }
        },
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 10,
                    "endIndex": 15,
                },
                "style": {"link": {"url": "www.example.com"}},
                "fields": "link",
            }
        },
    ]

    # Execute the requests.
    response = service.presentations().batchUpdate(
        presentationId=presentationId, body={"requests": requests}
    ).execute()
    return response
  except HttpError as error:
    # Handle errors in building the service or executing the request.
    print(f"An API error occurred: {error.resp.status} {error.content}")
    return None

```

--------------------------------

### Embed Linked Sheets Chart - Python

Source: https://developers.google.com/workspace/slides/api/guides/add-chart_hl=de

Embeds a Google Sheets chart into a Google Slides presentation using Python. The chart is linked, meaning updates in the spreadsheet will be reflected in the presentation. This function requires the presentation ID, the slide ID, the spreadsheet ID, and the chart ID from the sheet.

```python
def create_sheets_chart(presentation_id, page_id, spreadsheet_id, sheet_chart_id):
    # Define the chart size in EMU (English Metric Units).
    emu4M = {
        "magnitude": 4000000,
        "unit": "EMU"
    }
    presentation_chart_id = 'my_embedded_chart'

    requests = [
        {
            "createSheetsChart": {
                "objectId": presentation_chart_id,
                "spreadsheetId": spreadsheet_id,
                "chartId": sheet_chart_id,
                "linkingMode": "LINKED",
                "elementProperties": {
                    "pageObjectId": page_id,
                    "size": {
                        "height": emu4M,
                        "width": emu4M
                    },
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": 100000,
                        "translateY": 100000,
                        "unit": "EMU"
                    },
                },
            }
        }
    ]

    # Execute the request.
    body = {"requests": requests}
    response = (
        slides_service.presentations()
        .batchUpdate(presentationId=presentation_id, body=body)
        .execute()
    )
    print(f"Added a linked Sheets chart with ID: {presentation_chart_id}")
    return response


if __name__ == "__main__":
  # Put the presentation_id, Page_id of slides
  # spreadsheet_id and sheet_chart_id to be submitted.
  create_sheets_chart(
      "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4",
      "FIRSTSLIDE",
      "17eqFZl_WK4WVixX8PjvjfLD77DraoFwMDXeiHB3dvuM",
      "1107320627",
  )
```

--------------------------------

### Copy Presentation using Google Drive API (Python)

Source: https://developers.google.com/workspace/slides/api/guides/presentations_hl=de

Copies a Google Slides presentation using the Google Drive API in Python. This function handles authentication using default credentials and builds a Drive API service object. It then prepares the request body with the new presentation title and executes the copy command. The function returns the ID of the copied presentation or prints an error message if an HttpError occurs.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def copy_presentation(presentation_id, copy_title):
  """
  Creates the copy Presentation the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """

  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    drive_service = build("drive", "v3", credentials=creds)
    body = {"name": copy_title}
    drive_response = (
        drive_service.files().copy(fileId=presentation_id, body=body).execute()
    )
    presentation_copy_id = drive_response.get("id")

  except HttpError as error:
    print(f"An error occurred: {error}")
    print("Presentations  not copied")
    return error

  return presentation_copy_id
```

--------------------------------

### Reemplazar texto en una presentación - Google Slides API

Source: https://developers.google.com/workspace/slides/api/guides/merge_hl=es

Utiliza la solicitud `replaceAllText` del método `batchUpdate` de la API de Slides para reemplazar todas las instancias de una cadena de texto específica dentro de una presentación. Este método es útil para la combinación de datos, ya que simplifica la sustitución de texto sin necesidad de buscar y reemplazar cada instancia individualmente.

```python
from google.apps.slides.v1.model import ReplaceAllTextRequest

requests = [
    ReplaceAllTextRequest(replace_text='{{account-holder-name}}', contains_text='Nuevo titular de la cuenta'),
]

body = {
    'requests': requests
}

# Llamada a la API de Slides
# service.presentations().batchUpdate(presentationId=PRESENTATION_ID, body=body).execute()
```

--------------------------------

### Update Text Style in Google Slides Presentation (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling

This Python function updates the text style of a specified shape within a Google Slides presentation. It handles authentication using default credentials and makes a request to the Slides API to apply styling changes, such as bolding, italicizing, changing font color, size, and applying hyperlinks. The function requires the presentation ID and shape ID as input.

```Python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def text_style_update(presentation_id, shape_id):
  """
  create_sheets_chart the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    service = build("slides", "v1", credentials=creds)
    # Update the text style so that the first 5 characters are bolded
    # and italicized, the next 5 are displayed in blue 14 pt Times
    # New Roman font, and the next 5 are hyperlinked.
    requests = [

```

--------------------------------

### Actualizar un gráfico de Hojas de cálculo de Google existente en una diapositiva

Source: https://developers.google.com/workspace/slides/api/guides/add-chart_hl=es

Este código muestra cómo generar una solicitud `RefreshSheetsChartRequest` para actualizar un gráfico existente de Google Sheets en una presentación de Google Slides. Esto asegura que el gráfico refleje los datos más recientes de la hoja de cálculo vinculada.

```python
from google.protobuf.json_format import MessageToJson
from googleapiclient.discovery import build

def refresh_sheets_chart_request(presentation_id, object_id):
    """
    Crea una solicitud `RefreshSheetsChartRequest`.

    Args:
        presentation_id: El ID de la presentación.
        object_id: El ID del objeto del gráfico en la diapositiva.

    Returns:
        Un diccionario que representa la solicitud `RefreshSheetsChartRequest`.
    """
    request = {
        "refreshSheetsChart": {
            "presentationId": presentation_id,
            "objectId": object_id
        }
    }
    return request

# Ejemplo de uso:
# presentation_id = "tu_presentation_id"
# chart_object_id = "tu_chart_object_id"
# request = refresh_sheets_chart_request(presentation_id, chart_object_id)
# print(MessageToJson(request))

```

--------------------------------

### Create Textbox using Google Slides API (Python)

Source: https://developers.google.com/workspace/slides/api/guides/add-shape

This Python snippet demonstrates how to authenticate with the Google Slides API and create a new textbox on a specified page. It requires the google-api-python-client library and uses OAuth2 for authentication. The input includes page ID, and it outputs a request to create a shape element.

```python
from googleapiclient.discovery import build

# Assuming 'creds' is already authenticated and 'page_id' is defined
# For example:
# from google.auth import default
# creds, _ = default()
# page_id = 'YOUR_PAGE_ID'

service = build("slides", "v1", credentials=creds)

# Create a new square textbox, using the supplied element ID.
element_id = "MyTextBox_10"
pt350 = {"magnitude": 350, "unit": "PT"}

requests = [
    {
        "createShape": {
            "objectId": element_id,
            "shapeType": "TEXT_BOX",
            "elementProperties": {
                "pageObjectId": page_id,
                "size": {"height": pt350, "width": pt350},
                "transform": {
                    "scaleX": 1,
                    "scaleY": 1,
                    "translateX": 350,
                    "translateY": 100,
                    "unit": "PT",
                },
            },
        }
    },
    # Insert text into the box, using the supplied element ID.
    {
        # ... code to insert text would follow here
    }
]

# To execute the request:
# body = {"requests": requests}
# result = service.presentations().batchUpdate(presentationId=presentation_id, body=body).execute()
```

--------------------------------

### Update Text Style in Google Slides API (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=ru

This Python snippet shows how to update the text style of a specific shape in a Google Slides presentation using the Google Slides API. It defines a function `text_style_update` that takes the presentation ID and shape ID as input. The code includes standard imports for Google authentication and API client services. This snippet is a starting point for programmatic text style modifications in presentations.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def text_style_update(presentation_id, shape_id):
  """
  create_sheets_chart the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  """
  # ... (rest of the Python code would follow)
```

--------------------------------

### Create Slide - Python - Slides API

Source: https://developers.google.com/workspace/slides/api/guides/create-slide_hl=fa

Creates a new slide in a Google Slides presentation using the Slides API in Python. This snippet outlines the process of setting up the Slides API service with appropriate scopes and then executing a batch update request to add a new slide. The code includes placeholders for authentication and API calls, ready for implementation.

```python

```

--------------------------------

### Batch Update Request Format in Python

Source: https://developers.google.com/workspace/slides/api/guides/batch_hl=bn

Demonstrates the structure of a batch update request for the Google Slides API. A batch request is a single JSON request containing multiple, nested sub-requests, each specified by a `requests` property. The `requests` property is an array of individual request objects.

```python
import google.auth
from googleapiclient.discovery import build

credentials, project = google.auth.default()
slides_service = build('slides', 'v1', credentials=credentials)

# Define the batch update request body
requests = {
    'requests': [
        {
            'insertText': {
                'objectId': 'YOUR_OBJECT_ID',  # Replace with the actual object ID
                'text': 'New text to insert',
                'insertionPoint': 0
            }
        },
        {
            'updateTextStyle': {
                'objectId': 'YOUR_OBJECT_ID',  # Replace with the actual object ID
                'textRange': {
                    'type': 'ALL_TEXT'
                },
                'style': {
                    'bold': True
                },
                'fields': 'bold'
            }
        }
    ]
}

# Execute the batch update request
result = slides_service.presentations().batchUpdate(
    presentationId='YOUR_PRESENTATION_ID',  # Replace with your presentation ID
    body=requests).execute()
```

--------------------------------

### Update text style in Google Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=es-419

Updates text styles for a specified shape in a Google Slides presentation using Python. This function demonstrates applying bold, italic formatting, changing font properties, size, color, and adding hyperlinks to specific text ranges. It utilizes Google authentication and the Google API client library for Slides.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def text_style_update(presentation_id, shape_id):
  """
  create_sheets_chart the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    service = build("slides", "v1", credentials=creds)
    # Update the text style so that the first 5 characters are bolded
    # and italicized, the next 5 are displayed in blue 14 pt Times
    # New Roman font, and the next 5 are hyperlinked.
    requests = [
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 0,
                    "endIndex": 5,
                },
                "style": {"bold": True, "italic": True},
                "fields": "bold,italic",
            }
        },
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 5,
                    "endIndex": 10,
                },
                "style": {
                    "fontFamily": "Times New Roman",
                    "fontSize": {"magnitude": 14, "unit": "PT"},
                    "foregroundColor": {
                        "opaqueColor": {
                            "rgbColor": {
                                "blue": 1.0,
                                "green": 0.0,
                                "red": 0.0,
                            }
                        }
                    },
                },
                "fields": "foregroundColor,fontFamily,fontSize",
            }
        },
        {
            "updateTextStyle": {
                "objectId": shape_id,
                "textRange": {
                    "type": "FIXED_RANGE",
                    "startIndex": 10,
                    "endIndex": 15,
                },
                "style": {
                    "link": {
                        "url": "www.example.com"
                    }
                },
                "fields": "link",
            }
        },
    ]

    body = {"requests": requests}
    response = service.presentations().batchUpdate(presentationId=presentation_id, body=body).execute()
    print(f"Updated text style for shape: {shape_id}")
    return response
  except HttpError as error):
    print(f"An error occurred: {error}")
    return None

```

--------------------------------

### Add Bullets to Text in Shape (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=es-419

Adds arrow-diamond-disc bullets to all text within a specified shape in a Google Slides presentation using the Google API client library for Python. This snippet uses `google.auth.default` for authentication and requires the presentation ID and shape ID. It handles potential `HttpError` exceptions and prints the result.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def create_bulleted_text(presentation_id, shape_id):
  """
  Run create_bulleted_text the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    slides_service = build("slides", "v1", credentials=creds)
    # Add arrow-diamond-disc bullets to all text in the shape.
    requests = [
        {
            "createParagraphBullets": {
                "objectId": shape_id,
                "textRange": {"type": "ALL"},
                "bulletPreset": "BULLET_ARROW_DIAMOND_DISC",
            }
        }
    ]

    # Execute the requests.
    body = {"requests": requests}
    response = (
        slides_service.presentations()
        .batchUpdate(presentationId=presentation_id, body=body)
        .execute()
    )
    print(f"Added bullets to text in shape with ID: {shape_id}")

    return response
  except HttpError as error:
    print(f"An error occurred: {error}")
    return error


if __name__ == "__main__":
  # Put the presentation_id and shape_id
  # to be submitted.

```

--------------------------------

### Copy Presentation (Python)

Source: https://developers.google.com/workspace/slides/api/guides/presentations_hl=ar

This Python snippet demonstrates how to copy a Google Slides presentation using the Drive API. It loads default credentials, builds the Drive service, prepares the request body with the new presentation title, and executes the copy operation.

```APIDOC
## POST /v3/files/{fileId}/copy

### Description
Copies an existing Google Slides presentation. This operation uses the Drive API to create a duplicate of the specified presentation.

### Method
POST

### Endpoint
`/drive/v3/files/{fileId}/copy`

### Parameters
#### Path Parameters
- **fileId** (string) - Required - The ID of the presentation to copy.

#### Query Parameters
None

#### Request Body
- **name** (string) - Required - The title for the new copied presentation.

### Request Example
```json
{
  "name": "My Copied Presentation"
}
```

### Response
#### Success Response (200)
- **id** (string) - The ID of the newly created copied presentation.

#### Response Example
```json
{
  "id": "newly_created_presentation_id"
}
```
```

--------------------------------

### Create Slide in Google Slides API (Python)

Source: https://developers.google.com/workspace/slides/api/guides/create-slide_hl=fa

This Python snippet demonstrates how to create a new slide in a Google Slides presentation using the Slides API. It requires authentication credentials and specifies the presentation ID, the desired slide ID, and the slide layout. The function handles potential HTTP errors during the API call.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def create_slide(presentation_id, page_id):
  """
  Creates the Presentation the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    service = build("slides", "v1", credentials=creds)
    # Add a slide at index 1 using the predefined
    # 'TITLE_AND_TWO_COLUMNS' layout and the ID page_id.
    requests = [
        {
            "createSlide": {
                "objectId": page_id,
                "insertionIndex": "1",
                "slideLayoutReference": {
                    "predefinedLayout": "TITLE_AND_TWO_COLUMNS"
                },
            }
        }
    ]

    # If you wish to populate the slide with elements,
    # add element create requests here, using the page_id.

    # Execute the request.
    body = {"requests": requests}
    response = (
        service.presentations()
        .batchUpdate(presentationId=presentation_id, body=body)
        .execute()
    )
    create_slide_response = response.get("replies")[0].get("createSlide")
    print(f"Created slide with ID:{(create_slide_response.get('objectId'))}")
  except HttpError as error:
    print(f"An error occurred: {error}")
    print("Slides not created")
    return error

  return response


if __name__ == "__main__":
  # Put the presentation_id, Page_id of slides whose list needs
  # to be submitted.
  create_slide("12SQU9Ik-ShXecJoMtT-LlNwEPiFR7AadnxV2KiBXCnE", "My4ndpage")
```

--------------------------------

### Embed Linked Sheets Chart to Slides Presentation (Python)

Source: https://developers.google.com/workspace/slides/api/guides/add-chart_hl=bn

This Python snippet demonstrates how to embed a Google Sheets chart into a Google Slides presentation. It uses the `batchUpdate` method to create a linked chart, allowing it to be refreshed if the source Sheet is updated. Requires the `google-api-python-client` library.

```Python
from googleapiclient.errors import HttpError

def create_sheets_chart(presentation_id, page_id, spreadsheet_id, sheet_chart_id):
    slides_service = build('slides', 'v1', credentials=credentials)

    # Call the Slides API to create a batch update request.
    requests = [
        {
            'createSheetsChart': {
                'objectId': sheet_chart_id, # Use sheet_chart_id as object_id
                'spreadsheetId': spreadsheet_id,
                'chartId': sheet_chart_id, # Use sheet_chart_id as chart_id
                'linkingMode': 'LINKED',
                'elementProperties': {
                    'pageObjectId': page_id,
                    'size': {
                        'height': {
                            'magnitude': 4000000,
                            'unit': 'EMU'
                        },
                        'width': {
                            'magnitude': 4000000,
                            'unit': 'EMU'
                        }
                    },
                    'transform': {
                        'scaleX': 1,
                        'scaleY': 1,
                        'translateX': 100000,
                        'translateY': 100000,
                        'unit': 'EMU'
                    }
                }
            }
        }
    ]

    # Execute the request.
    body = {"requests": requests}
    try:
        response = (
            slides_service.presentations()
            .batchUpdate(presentationId=presentation_id, body=body)
            .execute()
        )
        print(f"Added a linked Sheets chart with ID: {sheet_chart_id}")
        return response
    except HttpError as error:
        print(f"An error occurred: {error}")
        return error


if __name__ == "__main__":
    # Put the presentation_id, Page_id of slides
    # spreadsheet_id and sheet_chart_id to be submitted.
    create_sheets_chart(
        "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4",
        "FIRSTSLIDE",
        "17eqFZl_WK4WVixX8PjvjfLD77DraoFwMDXeiHB3dvuM",
        "1107320627",
    )

```

--------------------------------

### Create Textbox and Insert Text in Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/add-shape_hl=zh-tw

This Python snippet demonstrates how to create a textbox and insert text into it within a Google Slides presentation using the batchUpdate method. It handles potential HttpErrors and extracts the object ID of the created shape from the response. It requires the presentation ID and page ID as input.

```python
from googleapiclient.errors import HttpError

def create_textbox_with_text(presentation_id, page_id):
    requests = [
        {
            "createShape": {
                "objectId": "MyTextBox_01",
                "shapeType": "TEXT_BOX",
                "elementProperties": {
                    "pageObjectId": page_id,
                    "size": {
                        "height": {
                            "magnitude": 350,
                            "unit": "PT"
                        },
                        "width": {
                            "magnitude": 350,
                            "unit": "PT"
                        }
                    },
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": 350,
                        "translateY": 100,
                        "unit": "PT"
                    }
                }
            }
        },
        {
            "insertText": {
                "objectId": "MyTextBox_01",
                "insertionIndex": 0,
                "text": "New Box Text Inserted!"
            }
        }
    ]

    body = {"requests": requests}
    try:
        response = (
            service.presentations()
            .batchUpdate(presentationId=presentation_id, body=body)
            .execute()
        )
        create_shape_response = response.get("replies")[0].get("createShape")
        print(f"Created textbox with ID:{(create_shape_response.get('objectId'))}")
    except HttpError as error:
        print(f"An error occurred: {error}")
        return error

    return response


if __name__ == "__main__":
  # Put the presentation_id, Page_id of slides whose list needs
  # to be submitted.
  create_textbox_with_text(
      "12SQU9Ik-ShXecJoMtT-LlNwEPiFR7AadnxV2KiBXCnE", "Myfirstpage"
  )
```

--------------------------------

### Refresh Sheets Chart in Python

Source: https://developers.google.com/workspace/slides/api/guides/add-chart_hl=ru

This Python code snippet shows how to refresh a linked Google Sheets chart in a Google Slides presentation using the Google Slides API. It utilizes the `build` function from `googleapiclient.discovery` to create a Slides service object. The function takes the presentation ID and chart ID as arguments and handles potential `HttpError` exceptions.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def refresh_sheets_chart(presentation_id, presentation_chart_id):
  """
  refresh_sheets_chart the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # build a service object for the Slides API
  service = build('slides', 'v1', credentials=creds)

  # Specify the presentation and chart ID
  presentation_id = presentation_id
  chart_id = presentation_chart_id

  body = {
      'requests': [
          {
              'refreshSheetsChart': {
                  'objectId': chart_id
              }
          }
      ]
  }

  try:
    result = service.presentations().batchUpdate(presentationId=presentation_id, body=body).execute()
    print(f"Successfully refreshed chart with ID: {chart_id}")
    return result
  except HttpError as error:
    # Handle errors, print them, and exit.
    print(f"An error occurred: {error}")
    return None

```

--------------------------------

### Embed Linked Sheets Chart in Python - Google Slides API

Source: https://developers.google.com/workspace/slides/api/guides/add-chart_hl=fr

This Python snippet embeds a Google Sheets chart into a specified slide in a Google Slides presentation. It uses the batchUpdate method to send a request containing the chart details, including the spreadsheet ID, chart ID, and linking mode set to 'LINKED' for automatic updates. Error handling for HTTP requests is included.

```Python
def create_sheets_chart(presentation_id, page_id, spreadsheet_id, sheet_chart_id):
    try:
        # Define chart size in EMU (English Metric Unit).
         EMU = 1000000
        chart_width = 6 * EMU
        chart_height = 4 * EMU

        requests = [
            {
                "createSheetsChart": {
                    "objectId": "my_embedded_chart",
                    "spreadsheetId": spreadsheet_id,
                    "chartId": sheet_chart_id,
                    "linkingMode": "LINKED",
                    "elementProperties": {
                        "pageObjectId": page_id,
                        "size": {
                            "height": {
                                "magnitude": chart_height,
                                "unit": "EMU",
                            },
                            "width": {
                                "magnitude": chart_width,
                                "unit": "EMU",
                            },
                        },
                        "transform": {
                            "scaleX": 1,
                            "scaleY": 1,
                            "translateX": 100000,
                            "translateY": 100000,
                            "unit": "EMU",
                        },
                    },
                },
            }
        ]

        # Execute the request.
        body = {"requests": requests}
        response = (
            slides_service.presentations()
            .batchUpdate(presentationId=presentation_id, body=body)
            .execute()
        )
        print(f"Added a linked Sheets chart with ID: {presentation_chart_id}")
        return response
    except HttpError as error:
        print(f"An error occurred: {error}")
        return error


if __name__ == "__main__":
  # Put the presentation_id, Page_id of slides
  # spreadsheet_id and sheet_chart_id to be submitted.
  create_sheets_chart(
      "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4",
      "FIRSTSLIDE",
      "17eqFZl_WK4WVixX8PjvjfLD77DraoFwMDXeiHB3dvuM",
      "1107320627",
  )

```

--------------------------------

### Create Textbox with Text (Python)

Source: https://developers.google.com/workspace/slides/api/guides/add-shape

This Python code snippet demonstrates how to create a textbox with text on a Google Slide.

```APIDOC
## POST /v1/presentations/{presentationId}:batchUpdate

### Description
Creates a textbox with specified text on a Google Slide using the batchUpdate method.

### Method
POST

### Endpoint
/v1/presentations/{presentationId}:batchUpdate

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to update.

#### Query Parameters
None

#### Request Body
- **requests** (array) - Required - An array of requests to be applied to the presentation.
  - **createShape** (object) - Defines the operation to create a shape (textbox).
    - **objectId** (string) - Required - The ID to assign to the new textbox.
    - **shapeType** (string) - Required - The type of shape to create (e.g., 'TEXT_BOX').
    - **elementProperties** (object) - Properties of the shape.
      - **pageId** (string) - Required - The ID of the page to add the shape to.
      - **size** (object) - The size of the shape.
        - **height** (object) - The height of the shape.
          - **magnitude** (number) - Required - The magnitude of the height.
          - **unit** (string) - Required - The unit of measurement (e.g., 'EM').
        - **width** (object) - The width of the shape.
          - **magnitude** (number) - Required - The magnitude of the width.
          - **unit** (string) - Required - The unit of measurement (e.g., 'EM').
      - **transform** (object) - The transform of the shape.
        - **scaleX** (number) - Required - The X scale factor.
        - **scaleY** (number) - Required - The Y scale factor.
        - **translateX** (number) - Required - The X translation.
        - **translateY** (number) - Required - The Y translation.
        - **unit** (string) - Required - The unit of measurement (e.g., 'EM').
  - **insertText** (object) - Defines the operation to insert text into the created shape.
    - **objectId** (string) - Required - The ID of the object (textbox) to insert text into.
    - **insertionIndex** (integer) - Required - The index at which to insert the text.
    - **text** (string) - Required - The text to be inserted.

### Request Example
```python
def create_textbox_with_text(presentation_id, page_id):
    """
    Creates the textbox with text, the user has access to.
    Load pre-authorized user credentials from the environment.
    TODO(developer) - See https://developers.google.com/identity
    """
    creds, _ = google.auth.default()
    # The ID token is used to authenticate the API calls.
    slidesService = build('slides', 'v1', credentials=creds)

    # Call the Slides API to create a textbox.
    requests = [
        {
            'createShape': {
                'objectId': 'myCustomTextboxId',
                'shapeType': 'TEXT_BOX',
                'elementProperties': {
                    'pageId': page_id,
                    'size': {
                        'height': {
                            'magnitude': 100,
                            'unit': 'PT'
                        },
                        'width': {
                            'magnitude': 200,
                            'unit': 'PT'
                        }
                    },
                    'transform': {
                        'scaleX': 1,
                        'scaleY': 1,
                        'translateX': 100,
                        'translateY': 100,
                        'unit': 'PT'
                    }
                }
            }
        },
        {
            'insertText': {
                'objectId': 'myCustomTextboxId',
                'insertionIndex': 0,
                'text': 'Hello World!'
            }
        }
    ]

    batch_update_request = {
        'requests': requests
    }

    try:
        response = (
            slidesService.presentations()
            .batchUpdate(presentationId=presentation_id, body=batch_update_request)
            .execute()
        )
        return response
    except HttpError as error:
        print(f'An error occurred: {error}')
        return None

```

### Response
#### Success Response (200)
- **replies** (array) - An array of replies corresponding to the requests.
  - **createShape** (object) - Contains information about the created shape.
    - **objectId** (string) - The ID of the newly created textbox.

#### Response Example
```json
{
  "replies": [
    {
      "createShape": {
        "objectId": "a1b2c3d4-e5f6-7890-1234-567890abcdef"
      }
    },
    {
      "insertText": {
        "objectId": "a1b2c3d4-e5f6-7890-1234-567890abcdef"
      }
    }
  ]
}
```
```

--------------------------------

### Python: Merge Image into Presentation

Source: https://developers.google.com/workspace/slides/api/guides/merge_hl=zh-tw

Duplicates a template presentation and uses the Slides API to replace shapes containing specific text with provided images. It requires the template presentation ID, image URL, and customer name as input. The function returns the API response and prints the ID of the created presentation and the number of shapes replaced.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def image_merging(template_presentation_id, image_url, customer_name):
  """image_merging require template_presentation_id,
  image_url and customer_name
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    slides_service = build("slides", "v1", credentials=creds)
    drive_service = build("drive", "v3", credentials=creds)
    logo_url = image_url

    customer_graphic_url = image_url

    # Duplicate the template presentation using the Drive API.
    copy_title = customer_name + " presentation"
    drive_response = (
        drive_service.files()
        .copy(fileId=template_presentation_id, body={"name": copy_title})
        .execute()
    )
    presentation_copy_id = drive_response.get("id")

    # Create the image merge (replaceAllShapesWithImage) requests.
    requests = []
    requests.append(
        {
            "replaceAllShapesWithImage": {
                "imageUrl": logo_url,
                "replaceMethod": "CENTER_INSIDE",
                "containsText": {
                    "text": "{{company-logo}}",
                    "matchCase": True,
                },
            }
        }
    )
    requests.append(
        {
            "replaceAllShapesWithImage": {
                "imageUrl": customer_graphic_url,
                "replaceMethod": "CENTER_INSIDE",
                "containsText": {
                    "text": "{{customer-graphic}}",
                    "matchCase": True,
                },
            }
        }
    )

    # Execute the requests.
    body = {"requests": requests}
    response = (
        slides_service.presentations()
        .batchUpdate(presentationId=presentation_copy_id, body=body)
        .execute()
    )

    # Count the number of replacements made.
    num_replacements = 0

    for reply in response.get("replies"):
      # add below line

      if reply.get("occurrencesChanged") is not None:
        # end tag
        num_replacements += reply.get("replaceAllShapesWithImage").get(
            "occurrencesChanged"
        )

    print(f"Created merged presentation with ID:{presentation_copy_id}")
    print(f"Replaced {num_replacements} shapes with images")
  except HttpError as error:
    print(f"An error occurred: {error}")
    print("Images is not merged")
    return error

  return response


if __name__ == "__main__":
  # Put the template_presentation_id, image_url and customer_name

  image_merging(
      "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4",
      "https://www.google.com/images/branding/""googlelogo/2x/googlelogo_color_272x92dp.png",
      "Fake Customer",
  )

```

--------------------------------

### Create and Embed Linked Google Sheets Chart in Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/add-chart_hl=bn

This Python snippet demonstrates how to embed a Google Sheets chart into a Google Slides presentation. It utilizes the `batchUpdate` method to create the chart, linking it to the Google Sheet. Ensure you have the `google-api-python-client` library installed and have authenticated your application.

```Python
from googleapiclient.errors import HttpError

def create_sheets_chart(presentation_id, page_id, spreadsheet_id, sheet_chart_id):
    """Creates and embeds a linked Sheets chart onto a slide.

    Args:
        presentation_id: The Google Slides presentation ID.
        page_id: The ID of the slide to add the chart to.
        spreadsheet_id: The Google Sheets spreadsheet ID.
        sheet_chart_id: The ID of the chart within the Google Sheet.

    Returns:
        The response from the batchUpdate API call.
    """
    slides_service = build('slides', 'v1', credentials=credentials)

    # Define chart creation request
    requests = [
        {
            "createSheetsChart": {
                "objectId": sheet_chart_id,
                "spreadsheetId": spreadsheet_id,
                "chartId": sheet_chart_id,
                "linkingMode": "LINKED",
                "elementProperties": {
                    "pageObjectId": page_id,
                    "size": {
                        "height": {
                            "magnitude": 4000000,
                            "unit": "EMU"
                        },
                        "width": {
                            "magnitude": 4000000,
                            "unit": "EMU"
                        },
                    },
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": 100000,
                        "translateY": 100000,
                        "unit": "EMU",
                    },
                },
            }
        }
    ]

    # Execute the request.
    body = {"requests": requests}
    response = (
        slides_service.presentations()
        .batchUpdate(presentationId=presentation_id, body=body)
        .execute()
    )
    print(f"Added a linked Sheets chart with ID: {sheet_chart_id}")
    return response


if __name__ == "__main__":
  # Put the presentation_id, Page_id of slides
  # spreadsheet_id and sheet_chart_id to be submitted.
  create_sheets_chart(
      "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4",
      "FIRSTSLIDE",
      "17eqFZl_WK4WVixX8PjvjfLD77DraoFwMDXeiHB3dvuM",
      "1107320627",
  )

```

--------------------------------

### Update Text Style in Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=bn

Updates the text style for a specified shape in a Google Slides presentation. This Python snippet demonstrates how to change font properties like bold, italic, font family, font size, color, and hyperlink for different text ranges within a shape. It utilizes the `google-api-python-client` library.

```python
from googleapiclient.errors import HttpError

def text_style_update(presentation_id, shape_id):
    try:
        # Construct the request body with update text style requests
        body = {
            "requests": [
                {
                    "updateTextStyle": {
                        "objectId": shape_id,
                        "textRange": {
                            "type": "FIXED_RANGE",
                            "startIndex": 0,
                            "endIndex": 5
                        },
                        "style": {
                            "bold": True,
                            "italic": True
                        },
                        "fields": "bold,italic"
                    }
                },
                {
                    "updateTextStyle": {
                        "objectId": shape_id,
                        "textRange": {
                            "type": "FIXED_RANGE",
                            "startIndex": 5,
                            "endIndex": 10
                        },
                        "style": {
                            "fontFamily": "Times New Roman",
                            "fontSize": {
                                "magnitude": 14,
                                "unit": "PT"
                            },
                            "foregroundColor": {
                                "opaqueColor": {
                                    "rgbColor": {
                                        "blue": 1.0,
                                        "green": 0.0,
                                        "red": 0.0
                                    }
                                }
                            }
                        },
                        "fields": "fontFamily,fontSize,foregroundColor"
                    }
                },
                {
                    "updateTextStyle": {
                        "objectId": shape_id,
                        "textRange": {
                            "type": "FIXED_RANGE",
                            "startIndex": 10,
                            "endIndex": 15
                        },
                        "style": {
                            "link": {
                                "url": "www.example.com"
                            }
                        },
                        "fields": "link"
                    }
                }
            ]
        }

        # Call the Slides API to update the presentation
        response = service.presentations().batchUpdate(presentationId=presentationId, body=body).execute()
        print(f"Updated the text style for shape with ID:{shape_id}")

        return response
    except HttpError as error:
        print(f"An error occurred: {error}")
        return error


if __name__ == "__main__":
    # Put the presentation_id, shape_id of slides
    # to be submitted.
    text_style_update(
        "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4", "MyTextBox_9"
    )

```

--------------------------------

### Initialize Google Slides API Service in Python

Source: https://developers.google.com/workspace/slides/api/guides/add-chart

Initializes the Google Slides API service client using provided credentials. This client is then used to make requests to the Slides API. Ensure you have the 'google-api-python-client' library installed.

```python
slides_service = build("slides", "v1", credentials=creds)
```

--------------------------------

### Create a textbox with text in Python

Source: https://developers.google.com/workspace/slides/api/guides/add-shape_hl=pl

This Python snippet demonstrates how to create a textbox and insert text into it using the Google Slides API. It requires the `google-api-python-client` library and authentication credentials. The function takes a presentation ID and a page ID as input and prints the object ID of the created textbox. Error handling for `HttpError` is included.

```python
from googleapiclient.errors import HttpError

def create_textbox_with_text(presentation_id, page_id):
    requests = [
        {
            "createShape": {
                "objectId": "MyTextBox_01",
                "shapeType": "TEXT_BOX",
                "elementProperties": {
                    "pageObjectId": page_id,
                    "size": {
                        "height": {
                            "magnitude": 350,
                            "unit": "PT"
                        },
                        "width": {
                            "magnitude": 350,
                            "unit": "PT"
                        }
                    },
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": 350,
                        "translateY": 100,
                        "unit": "PT"
                    }
                }
            }
        },
        {
            "insertText": {
                "objectId": "MyTextBox_01",
                "insertionIndex": 0,
                "text": "New Box Text Inserted!"
            }
        },
    ]

    # Execute the request.
    body = {"requests": requests}
    try:
        response = (
            service.presentations()
            .batchUpdate(presentationId=presentation_id, body=body)
            .execute()
        )
        create_shape_response = response.get("replies")[0].get("createShape")
        print(f"Created textbox with ID:{(create_shape_response.get('objectId'))}")
    except HttpError as error:
        print(f"An error occurred: {error}")
        return error

    return response


if __name__ == "__main__":
  # Put the presentation_id, Page_id of slides whose list needs
  # to be submitted.
  create_textbox_with_text(
      "12SQU9Ik-ShXecJoMtT-LlNwEPiFR7AadnxV2KiBXCnE", "Myfirstpage"
  )
```

--------------------------------

### Create Slide using Google Slides API (Python)

Source: https://developers.google.com/workspace/slides/api/guides/create-slide_hl=ru

This Python code snippet illustrates how to create a slide in a Google Slides presentation using the Slides API. It relies on the google-api-python-client library and Google authentication. The function `create_slide` takes the presentation ID and an optional page ID as input. It loads credentials, builds the Slides service, and prepares a request to add a new slide. Error handling for HttpError is also included.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def create_slide(presentation_id, page_id):
  """
  Creates the Presentation the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()

```

--------------------------------

### Create Textbox with Text (Python)

Source: https://developers.google.com/workspace/slides/api/guides/add-shape_hl=fr

This snippet demonstrates how to create a new textbox and insert text into it within a Google Slides presentation using Python.

```APIDOC
## POST /v1/presentations/{presentationId}:batchUpdate

### Description
Creates a new textbox with specified properties and inserts text into it on a given page of a Google Slides presentation.

### Method
POST

### Endpoint
/v1/presentations/{presentationId}:batchUpdate

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to update.
- **page_id** (string) - Required - The ID of the page where the textbox will be created.

#### Request Body
- **requests** (array) - Required - An array of requests to perform.
  - **createShape** (object) - Defines the properties of the shape to be created.
    - **objectId** (string) - Required - The ID to assign to the new textbox.
    - **shapeType** (string) - Required - The type of shape, should be 'TEXT_BOX'.
    - **elementProperties** (object) - Properties of the textbox.
      - **pageObjectId** (string) - Required - The ID of the page to add the textbox to.
      - **size** (object) - The size of the textbox.
        - **height** (object) - The height of the textbox.
          - **magnitude** (number) - Required - The magnitude of the height.
          - **unit** (string) - Required - The unit of measurement (e.g., 'PT').
        - **width** (object) - The width of the textbox.
          - **magnitude** (number) - Required - The magnitude of the width.
          - **unit** (string) - Required - The unit of measurement (e.g., 'PT').
      - **transform** (object) - The transformation of the textbox.
        - **scaleX** (number) - Required - The X scale factor.
        - **scaleY** (number) - Required - The Y scale factor.
        - **translateX** (number) - Required - The X translation.
        - **translateY** (number) - Required - The Y translation.
        - **unit** (string) - Required - The unit of measurement (e.g., 'PT').
  - **insertText** (object) - Defines the text to insert into a shape.
    - **objectId** (string) - Required - The ID of the object to insert text into.
    - **insertionIndex** (integer) - Required - The index at which to insert the text.
    - **text** (string) - Required - The text to insert.

### Request Example
```json
{
  "requests": [
    {
      "createShape": {
        "objectId": "MyTextBox_10",
        "shapeType": "TEXT_BOX",
        "elementProperties": {
          "pageObjectId": "page_id",
          "size": {"height": {"magnitude": 350, "unit": "PT"}, "width": {"magnitude": 350, "unit": "PT"}},
          "transform": {
            "scaleX": 1, "scaleY": 1, "translateX": 350, "translateY": 100, "unit": "PT"
          }
        }
      }
    },
    {
      "insertText": {
        "objectId": "MyTextBox_10",
        "insertionIndex": 0,
        "text": "New Box Text Inserted!"
      }
    }
  ]
}
```

### Response
#### Success Response (200)
- **replies** (array) - A list of replies for each request.
  - **createShape** (object) - Contains information about the created shape.
    - **objectId** (string) - The ID of the created shape.

#### Response Example
```json
{
  "replies": [
    {
      "createShape": {
        "objectId": "MyTextBox_10"
      }
    }
  ]
}
```
```

--------------------------------

### Create Linked Sheets Chart in Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/add-chart_hl=it

Creates a new linked chart from a Google Sheet onto a specified page in a Google Slides presentation using Python. The chart is identified by its object ID and linked to the source spreadsheet and chart ID. The 'LINKED' linking mode ensures chart updates if the source Sheet changes. Requires authentication with Drive scope.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def create_sheets_chart(
    presentation_id, page_id, spreadsheet_id, sheet_chart_id
):
  """
  create_sheets_chart the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    slides_service = build("slides", "v1", credentials=creds)
    # Embed a Sheets chart (indicated by the spreadsheet_id and
    # sheet_chart_id) onto a page in the presentation.
    # Setting the linking mode as "LINKED" allows the
    # chart to be refreshed if the Sheets version is updated.

    emu4m = {"magnitude": 4000000, "unit": "EMU"}

    presentation_chart_id = "MyEmbeddedChart"
    requests = [
        {
            "createSheetsChart": {
                "objectId": presentation_chart_id,
                "spreadsheetId": spreadsheet_id,
                "chartId": sheet_chart_id,
                "linkingMode": "LINKED",
                "elementProperties": {
                    "pageObjectId": page_id,
                    "size": {"height": emu4m, "width": emu4m},
                    "transform": {

```

--------------------------------

### Create Textbox with Text using Slides API (Python)

Source: https://developers.google.com/workspace/slides/api/guides/add-shape_hl=ru

This Python code snippet shows how to create a textbox with text in a Google Slides presentation using the Slides API. It requires authentication via google.auth and uses the build function to create a service object. The batchUpdate method is then called to add the textbox.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def create_textbox_with_text(presentation_id, page_id):
  """
  Creates the textbox with text, the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:

```

--------------------------------

### Python: Create Image in Google Slides

Source: https://developers.google.com/workspace/slides/api/guides/add-image

This Python function `create_image` adds an image to a specified page in a Google Slides presentation. It requires the `google-auth` and `google-api-python-client` libraries. The function authenticates the user, builds the Slides API service, defines the image URL and properties, and constructs a request to insert the image. It handles potential `HttpError` exceptions.

```Python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def create_image(presentation_id, page_id):
  """
  Creates images the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """

  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    service = build("slides", "v1", credentials=creds)
    # pylint: disable = invalid-name
    IMAGE_URL = (
        "https://www.google.com/images/branding/" 
        "googlelogo/2x/googlelogo_color_272x92dp.png"
    )
    # pylint: disable=invalid-name
    requests = []
    image_id = "MyImage_11"
    emu4M = {"magnitude": 4000000, "unit": "EMU"}
    requests.append(

```

--------------------------------

### Refresh Sheets Chart with Python

Source: https://developers.google.com/workspace/slides/api/guides/add-chart_hl=ar

Refreshes an embedded Google Sheets chart in a Google Slides presentation using the Google API client library for Python. It loads pre-authorized credentials and uses the build function to create a Slides API service object. A batchUpdate request is then executed to refresh the specified chart.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def refresh_sheets_chart(presentation_id, presentation_chart_id):
  """
  refresh_sheets_chart the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    slides_service = build("slides", "v1", credentials=creds)
    # Refresh an existing linked Sheets chart embedded in a presentation.
    requests = [{"refreshSheetsChart": {"objectId": presentation_chart_id}}]

    # Execute the request.
    body = {"requests": requests}
    response = (
        slides_service.presentations()
        .batchUpdate(presentationId=presentation_id, body=body)
        .execute()
    )
    print(f"Refreshed a linked Sheets chart with ID:{presentation_chart_id}")
    return response
  except HttpError as error:
    print(f"An error occurred: {error}")
    return error


if __name__ == "__main__":
  # Put the presentation_id, presentation_chart_id
  # to be submitted.
  refresh_sheets_chart(
      "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4", "1107320627"
  )
```

--------------------------------

### Create Textbox with Text in Python - Google Workspace Slides API

Source: https://developers.google.com/workspace/slides/api/guides/add-shape_hl=bn

This Python snippet shows how to create a new textbox and insert text into it using the Google Slides API. It requires the `google-api-python-client` library and authentication credentials. The function takes a presentation ID and page ID as input and outputs the ID of the newly created textbox.

```python
from googleapiclient.errors import HttpError

def create_textbox_with_text(presentation_id, page_id):
    # The ID of the presentation to update.
    # presentation_id = "YOUR_PRESENTATION_ID"
    # The ID of the page to add the textbox to.
    # page_id = "YOUR_PAGE_ID"

    requests = [
        {
            "createShape": {
                "objectId": "NewBox",
                "shapeType": "TEXT_BOX",
                "elementProperties": {
                    "pageObjectId": page_id,
                    "size": {
                        "height": {
                            "magnitude": 350,
                            "unit": "PT"
                        },
                        "width": {
                            "magnitude": 350,
                            "unit": "PT"
                        }
                    },
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": 350,
                        "translateY": 100,
                        "unit": "PT"
                    }
                }
            }
        },
        {
            "insertText": {
                "objectId": "NewBox",
                "insertionIndex": 0,
                "text": "New Box Text Inserted!"
            }
        },
    ]

    # Execute the request.
    body = {"requests": requests}
    try:
        response = (
            service.presentations()
            .batchUpdate(presentationId=presentation_id, body=body)
            .execute()
        )
        create_shape_response = response.get("replies")[0].get("createShape")
        print(f"Created textbox with ID:{(create_shape_response.get('objectId'))}")
    except HttpError as error:
        print(f"An error occurred: {error}")

        return error

    return response


if __name__ == "__main__":
  # Put the presentation_id, Page_id of slides whose list needs
  # to be submitted.
  create_textbox_with_text(
      "12SQU9Ik-ShXecJoMtT-LlNwEPiFR7AadnxV2KiBXCnE", "Myfirstpage"
  )

```

--------------------------------

### Create Textbox with Text - Python

Source: https://developers.google.com/workspace/slides/api/guides/add-shape

This Python snippet shows how to create a textbox containing specific text on a Google Slides page using the Slides API. It utilizes the `googleapiclient` library and requires pre-authorized user credentials. The function takes the presentation ID and the target page ID as input.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def create_textbox_with_text(presentation_id, page_id):
  """
  Creates the textbox with text, the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
```

--------------------------------

### Create Slide in Google Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/create-slide_hl=zh-tw

This Python snippet demonstrates how to create a new slide in a Google Slides presentation using the Slides API. It requires the `google-api-python-client` library and loads pre-authorized user credentials. The function takes `presentationId` and `page_id` as input and prints the ID of the newly created slide. Error handling for API calls is included.

```python
from google.apps.script.containers.ui import Ui
from google.auth import default
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def create_slide(presentation_id, page_id):
  """
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = default()
  # pylint: disable=maybe-no-member
  try:
    service = build("slides", "v1", credentials=creds)
    # Add a slide at index 1 using the predefined
    # 'TITLE_AND_TWO_COLUMNS' layout and the ID page_id.
    requests = [
        {
            "createSlide": {
                "objectId": page_id,
                "insertionIndex": "1",
                "slideLayoutReference": {
                    "predefinedLayout": "TITLE_AND_TWO_COLUMNS"
                },
            }
        }
    ]

    # If you wish to populate the slide with elements,
    # add element create requests here, using the page_id.

    # Execute the request.
    body = {"requests": requests}
    response = (
        service.presentations()
        .batchUpdate(presentationId=presentation_id, body=body)
        .execute()
    )
    create_slide_response = response.get("replies")[0].get("createSlide")
    print(f"Created slide with ID:{(create_slide_response.get('objectId'))}")
  except HttpError as error:
    print(f"An error occurred: {error}")
    print("Slides not created")
    return error

  return response


if __name__ == "__main__":
  # Put the presentation_id, Page_id of slides whose list needs
  # to be submitted.
  create_slide("12SQU9Ik-ShXecJoMtT-LlNwEPiFR7AadnxV2KiBXCnE", "My4ndpage")
```

--------------------------------

### Replace Text in Shape using Google Slides API (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling

This snippet shows how to replace existing text within a shape on a Google Slides presentation. It first removes all text from the specified shape and then inserts new replacement text. This requires the `shape_id`, `replacement_text`, and `presentation_id` as inputs. Authentication is handled using default Google credentials.

```python
"""
  Run simple_text_replace the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    slides_service = build("slides", "v1", credentials=creds)
    # Remove existing text in the shape, then insert new text.
    requests = []
    requests.append(
        {"deleteText": {"objectId": shape_id, "textRange": {"type": "ALL"}}}
    )
    requests.append(
        {
            "insertText": {
                "objectId": shape_id,
                "insertionIndex": 0,
                "text": replacement_text,
            }
        }
    )

    # Execute the requests.
    body = {"requests": requests}
    response = (
        slides_service.presentations()
        .batchUpdate(presentationId=presentation_id, body=body)
    )
```

--------------------------------

### Embed Linked Google Sheets Chart in Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/add-chart_hl=es

This Python code embeds a Google Sheets chart into a specified slide in a Google Slides presentation. It uses the `batchUpdate` method of the Slides API. The chart is linked to the Google Sheet, allowing it to be refreshed if the source sheet is updated. Requires the `google-api-python-client` library.

```python
from googleapiclient.errors import HttpError

def create_sheets_chart(presentation_id, page_id, spreadsheet_id, sheet_chart_id):
    """Embeds a chart from Google Sheets into a presentation.

    Args:
        presentation_id: The ID of the presentation to update.
        page_id: The ID of the slide to add the chart to.
        spreadsheet_id: The ID of the Google Sheet containing the chart.
        sheet_chart_id: The ID of the chart within the Google Sheet.

    Returns:
        The response from the batchUpdate request, or an HttpError.
    """
    try:
        # Define the chart to be inserted.
        requests = [
            {
                "createSheetsChart": {
                    "objectId": sheet_chart_id,
                    "spreadsheetId": spreadsheet_id,
                    "chartId": sheet_chart_id,
                    "linkingMode": "LINKED",
                    "elementProperties": {
                        "pageObjectId": page_id,
                        "size": {
                            "height": {
                                "magnitude": 4000000,
                                "unit": "EMU"
                            },
                            "width": {
                                "magnitude": 4000000,
                                "unit": "EMU"
                            }
                        },
                        "transform": {
                            "scaleX": 1,
                            "scaleY": 1,
                            "translateX": 100000,
                            "translateY": 100000,
                            "unit": "EMU",
                        },
                    },
                }
            }
        ]

        # Execute the request.
        body = {"requests": requests}
        response = (
            slides_service.presentations()
            .batchUpdate(presentationId=presentation_id, body=body)
            .execute()
        )
        print(f"Added a linked Sheets chart with ID: {sheet_chart_id}")
        return response
    except HttpError as error:
        print(f"An error occurred: {error}")
        return error


if __name__ == "__main__":
  # Put the presentation_id, Page_id of slides
  # spreadsheet_id and sheet_chart_id to be submitted.
  create_sheets_chart(
      "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4",
      "FIRSTSLIDE",
      "17eqFZl_WK4WVixX8PjvjfLD77DraoFwMDXeiHB3dvuM",
      "1107320627",
  )

```

--------------------------------

### Create Slide in Presentation - Python

Source: https://developers.google.com/workspace/slides/api/guides/create-slide_hl=hi

This Python snippet demonstrates how to create a new slide in a Google Slides presentation using the Google API client library. It authenticates using `google-auth`, creates a Slides API service object, and then executes a `batchUpdate` request containing a `createSlide` operation. Error handling for common API issues is recommended.

```python
import google.auth

# The ID of the presentation to update.
# TODO(developer): Uncomment the following line before running the sample.
# presentationId = 'YOUR_PRESENTATION_ID'

def create_slide(presentationId):
    # Create Slide API service
    store = google.auth.default(scopes=['https://www.googleapis.com/auth/presentations'])
    cred, project = store
    service = google.auth.transport.requests.AuthorizedSession(cred)

    # Request body for creating a slide
    requests = {
        'requests': [
            {
                'createSlide': {
                    'objectId': 'YOUR_SLIDE_ID',
                    'insertionIndex': '0',
                    'slideLayoutReference': {
                        'predefinedLayout': 'TITLE_ONLY'
                    }
                }
            }
        ]
    }

    # Make the API request
    response = service.post(f'https://slides.googleapis.com/v1/presentations/{presentationId}:batchUpdate',
                            json=requests)
    # Print the slide ID
    print(f"Created slide ID: {response.json()['replies'][0]['createSlide']['objectId']}")
    return response.json()['replies'][0]


if __name__ == '__main__':
    create_slide(presentationId)

```

--------------------------------

### Add Bullets to Shape Text (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=id

Adds bullet points to text within a specified shape in a Google Slides presentation using the Python client library. This function uses `google.auth.default()` for authentication and the `googleapis.discovery.build` utility to create a Slides API service object. It then executes a `batchUpdate` request to apply bullet formatting to all text in the shape, printing a confirmation message.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def create_bulleted_text(presentation_id, shape_id):
  """
  Run create_bulleted_text the user has access to.
  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds, _ = google.auth.default()
  # pylint: disable=maybe-no-member
  try:
    slides_service = build("slides", "v1", credentials=creds)
    # Add arrow-diamond-disc bullets to all text in the shape.
    requests = [
        {
            "createParagraphBullets": {
                "objectId": shape_id,
                "textRange": {"type": "ALL"},
                "bulletPreset": "BULLET_ARROW_DIAMOND_DISC",
            }
        }
    ]

    # Execute the requests.
    body = {"requests": requests}
    response = (
        slides_service.presentations()
        .batchUpdate(presentationId=presentation_id, body=body)
        .execute()
    )
    print(f"Added bullets to text in shape with ID: {shape_id}")

    return response
  except HttpError as error:
    print(f"An error occurred: {error}")
    return error


if __name__ == "__main__":
  # Put the presentation_id and shape_id

```

--------------------------------

### Create Slide in Python - Slides API

Source: https://developers.google.com/workspace/slides/api/guides/create-slide_hl=ar

This Python snippet provides the necessary imports for creating a slide using the Google Slides API. It includes authentication setup using `google-auth` and service building with `google-api-python-client`. The actual slide creation logic would follow, utilizing the `build` function to create a service object and then calling the `batchUpdate` method. Error handling for `HttpError` is also included.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError



```

--------------------------------

### Create Textbox in Google Slides using Python

Source: https://developers.google.com/workspace/slides/api/guides/add-shape_hl=ru

This Python snippet demonstrates how to create a textbox with specified text on a Google Slide. It utilizes the Google Slides API, specifically the `batchUpdate` method to add a new shape. The code includes error handling for API requests and prints the ID of the newly created textbox.

```python
from googleapiclient.errors import HttpError

def create_textbox_with_text(presentation_id, page_id):
    """Creates a textbox with text on a presentation.

    Args:
        presentation_id: The ID of the presentation to update.
        page_id: The page ID to add the shape to.

    Returns:
        The response from the batchUpdate call.
    """
    try:
        requests = [
            {
                "createShape": {
                    "textProperties": {
                        "content": "New Box Text Inserted!"
                    },
                    "shapeProperties": {
                        "shapeType": "TEXT_BOX",
                        "transform": {
                            "scaleX": 1,
                            "scaleY": 1,
                            "translateX": 100,
                            "translateY": 100,
                            "unit": "EM எப்படி"
                        }
                    },
                    "placeholder" : {
                        "type" : "BODY",
                        "parentIndex" : 0
                    }
                }
            }
        ]

        body = {"requests": requests}
        response = (
            service.presentations()
            .batchUpdate(presentationId=presentation_id, body=body)
            .execute()
        )
        create_shape_response = response.get("replies")[0].get("createShape")
        print(f"Created textbox with ID: {(create_shape_response.get('objectId'))}")
    except HttpError as error:
        print(f"An error occurred: {error}")

        return error

    return response


if __name__ == "__main__":
  create_textbox_with_text(
      "12SQU9Ik-ShXecJoMtT-LlNwEPiFR7AadnxV2KiBXCnE", "Myfirstpage"
  )
```

--------------------------------

### Create Textbox with Text (Python)

Source: https://developers.google.com/workspace/slides/api/guides/add-shape_hl=hi

This Python snippet demonstrates how to create a new textbox with specified text on a Google Slide using the Slides API.

```APIDOC
## POST /v1/presentations/{presentationId}:batchUpdate

### Description
Creates a new textbox with specified text on a Google Slide.

### Method
POST

### Endpoint
`https://slides.googleapis.com/v1/presentations/{presentationId}:batchUpdate`

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to update.

#### Query Parameters
None

#### Request Body
- **requests** (array) - Required - A list of requests to perform.
  - **createShape** (object) - Creates a new shape.
    - **objectId** (string) - Required - The object ID for the shape.
    - **shapeType** (string) - Required - The type of shape to create. Use 'TEXT_BOX'.
    - **elementProperties** (object) - Properties of the page element.
      - **pageObjectId** (string) - Required - The page to create the shape on.
      - **size** (object) - The size of the shape.
        - **height** (object) - The height of the shape.
          - **magnitude** (number) - Required - The magnitude of the height.
          - **unit** (string) - Required - The unit of the height (e.g., 'PT').
        - **width** (object) - The width of the shape.
          - **magnitude** (number) - Required - The magnitude of the width.
          - **unit** (string) - Required - The unit of the width (e.g., 'PT').
      - **transform** (object) - The transform for the shape.
        - **scaleX** (number) - Required - The scale factor for the X-axis.
        - **scaleY** (number) - Required - The scale factor for the Y-axis.
        - **translateX** (number) - Required - The translation distance on the X-axis.
        - **translateY** (number) - Required - The translation distance on the Y-axis.
        - **unit** (string) - Required - The unit for translation (e.g., 'PT').
  - **insertText** (object) - Inserts text into a shape.
    - **objectId** (string) - Required - The object ID of the shape to insert text into.
    - **insertionIndex** (integer) - Required - The index at which to insert the text.
    - **text** (string) - Required - The text to insert.

### Request Example
```json
{
  "requests": [
    {
      "createShape": {
        "objectId": "MyTextBox_01",
        "shapeType": "TEXT_BOX",
        "elementProperties": {
          "pageObjectId": "MyPageId",
          "size": {
            "height": {"magnitude": 350, "unit": "PT"},
            "width": {"magnitude": 350, "unit": "PT"}
          },
          "transform": {
            "scaleX": 1,
            "scaleY": 1,
            "translateX": 350,
            "translateY": 100,
            "unit": "PT"
          }
        }
      }
    },
    {
      "insertText": {
        "objectId": "MyTextBox_01",
        "insertionIndex": 0,
        "text": "New Box Text Inserted!"
      }
    }
  ]
}
```

### Response
#### Success Response (200)
- **replies** (array) - A list of replies corresponding to the requests.
  - **createShape** (object) - Contains information about the created shape.
    - **objectId** (string) - The object ID of the created shape.

#### Response Example
```json
{
  "replies": [
    {
      "createShape": {
        "objectId": "1234567890abcdef"
      }
    }
  ]
}
```
```

--------------------------------

### Update Text Style in Google Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=de

Updates the text style of a specified shape within a Google Slides presentation. It demonstrates how to apply bold, italic, font size, color, and hyperlink formatting to different ranges of text within a shape. Requires the Google Slides API client library and authentication.

```python
from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

SCOPES = ["https://www.googleapis.com/auth/presentations"]
SERVICE_ACCOUNT_FILE = "path/to/your/credentials.json"

def text_style_update(presentation_id, shape_id):
    """Updates the text style of a shape in a presentation.

    Args:
        presentation_id: The ID of the presentation to update.
        shape_id: The ID of the shape to update.
    """
    creds = None
    creds = service_account.Credentials.from_service_account_file(
        SERVICE_ACCOUNT_FILE, scopes=SCOPES
    )

    service = build("slides", "v1", credentials=creds)

    # Define the updates to make.
    requests = [
        {
            "update_text_style": {
                "object_id": shape_id,
                "text_range": {
                    "type": "FIXED_RANGE",
                    "startIndex": 0,
                    "endIndex": 5,
                },
                "style": {"bold": True, "italic": True},
                "fields": "bold,italic",
            }
        },
        {
            "update_text_style": {
                "object_id": shape_id,
                "text_range": {
                    "type": "FIXED_RANGE",
                    "startIndex": 5,
                    "endIndex": 10,
                },
                "style": {
                    "font_family": "Times New Roman",
                    "font_size": {"magnitude": 14, "unit": "PT"},
                    "foreground_color": {
                        "opaque_color": {
                            "rgb_color": {"blue": 1.0, "green": 0.0, "red": 0.0}
                        }
                    },
                },
                "fields": "font_family,font_size,foreground_color",
            }
        },
        {
            "update_text_style": {
                "object_id": shape_id,
                "text_range": {
                    "type": "FIXED_RANGE",
                    "startIndex": 10,
                    "endIndex": 15,
                },
                "style": {"link": {"url": "www.example.com"}},
                "fields": "link",
            }
        },
    ]

    # Execute the requests.
    body = {"requests": requests}
    try:
        response = (
            service.presentations()
            .batchUpdate(presentationId=presentation_id, body=body)
            .execute()
        )
        print(f"Updated the text style for shape with ID:{shape_id}")

        return response
    except HttpError as error:
        print(f"An error occurred: {error}")
        return error


if __name__ == "__main__":
    # Put the presentation_id, shape_id of slides
    # to be submitted.
    text_style_update(
        "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4", "MyTextBox_9"
    )

```

--------------------------------

### Create and Insert into Textbox using Slides API (Python)

Source: https://developers.google.com/workspace/slides/api/guides/add-shape_hl=ru

This Python snippet demonstrates how to initialize the Slides API service using provided credentials. It then constructs a request to create a new square textbox on a specified page and insert text into it. The code defines the textbox's ID, size, and position, and requires valid `slides` service object and `page_id`.

```python
service = build("slides", "v1", credentials=creds)
# Create a new square textbox, using the supplied element ID.
element_id = "MyTextBox_10"
pt350 = {"magnitude": 350, "unit": "PT"}
requests = [
    {
        "createShape": {
            "objectId": element_id,
            "shapeType": "TEXT_BOX",
            "elementProperties": {
                "pageObjectId": page_id,
                "size": {"height": pt350, "width": pt350},
                "transform": {
                    "scaleX": 1,
                    "scaleY": 1,
                    "translateX": 350,
                    "translateY": 100,
                    "unit": "PT",
                },
            },
        }
    },
    # Insert text into the box, using the supplied element ID.
    {
        "insertText": {
            "objectId": element_id,
            "insertionIndex": 0,

```

--------------------------------

### Replace shapes with images using Slides API

Source: https://developers.google.com/workspace/slides/api/guides/merge

Illustrates how to use the `replaceAllShapesWithImage` request within the Slides API's `batchUpdate` method to replace shapes in a presentation with images. This is useful for dynamically updating image content within a template.

```Python
def merge_image(presentation_id, shape_id, image_url):
    """Replace a shape with an image in a presentation.

    Args:
        presentation_id: The ID of the presentation to update.
        shape_id: The ID of the shape to replace.
        image_url: The URL of the image to insert.
    """
    # Use the Slides API's batchUpdate method with a ReplaceAllShapesWithImageRequest.
    requests = [
        {
            "replaceAllShapesWithImage": {
                "imageUrl": image_url,
                "replaceShapeWithImageFields": [
                    "shape",
                    "image"
                ],
                "shapeId": shape_id
            }
        }
    ]

    # Execute the batch update.
    slides_service.presentations().batchUpdate(
        presentationId=presentation_id, body={'requests': requests}).execute()
```

--------------------------------

### Batch Update Text Style - Python

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=zh-tw

This Python snippet shows how to use the `batchUpdate` method to apply various text style changes to a specified shape within a Google Slides presentation.

```APIDOC
## POST /v1/presentations/{presentationId}:batchUpdate

### Description
Updates the text style of a shape by applying a batch of modifications.

### Method
POST

### Endpoint
/v1/presentations/{presentationId}:batchUpdate

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to update.

#### Request Body
- **requests** (array) - Required - A list of update requests to apply.
  - **updateTextStyle** (object) - Specifies the text style update.
    - **objectId** (string) - Required - The ID of the object (e.g., shape) to update.
    - **textRange** (object) - Required - The range of text to apply the style to.
      - **type** (string) - Required - The type of text range (e.g., 'FIXED_RANGE').
      - **startIndex** (integer) - Required - The starting index of the text range.
      - **endIndex** (integer) - Required - The ending index of the text range.
    - **style** (object) - The style to apply.
      - **bold** (boolean) - Optional - Whether the text should be bold.
      - **italic** (boolean) - Optional - Whether the text should be italic.
      - **fontFamily** (string) - Optional - The font family name.
      - **fontSize** (object) - Optional - The font size.
        - **magnitude** (number) - Required - The magnitude of the font size.
        - **unit** (string) - Required - The unit of the font size (e.g., 'PT').
      - **foregroundColor** (object) - Optional - The foreground color.
        - **opaqueColor** (object) - Required - The opaque color.
          - **rgbColor** (object) - Required - The RGB color.
            - **red** (number) - Required - The red component (0.0 to 1.0).
            - **green** (number) - Required - The green component (0.0 to 1.0).
            - **blue** (number) - Required - The blue component (0.0 to 1.0).
      - **link** (object) - Optional - The hyperlink.
        - **url** (string) - Required - The URL of the hyperlink.
    - **fields** (string) - Required - A comma-separated list of fields to update (e.g., 'bold,italic,foregroundColor,fontFamily,fontSize,link').

### Request Example
```json
{
  "requests": [
    {
      "updateTextStyle": {
        "objectId": "shape_id",
        "textRange": {
          "type": "FIXED_RANGE",
          "startIndex": 0,
          "endIndex": 5
        },
        "style": {"bold": true, "italic": true},
        "fields": "bold,italic"
      }
    },
    {
      "updateTextStyle": {
        "objectId": "shape_id",
        "textRange": {
          "type": "FIXED_RANGE",
          "startIndex": 5,
          "endIndex": 10
        },
        "style": {
          "fontFamily": "Times New Roman",
          "fontSize": {"magnitude": 14, "unit": "PT"},
          "foregroundColor": {
            "opaqueColor": {
              "rgbColor": {"blue": 1.0, "green": 0.0, "red": 0.0}
            }
          }
        },
        "fields": "foregroundColor,fontFamily,fontSize"
      }
    },
    {
      "updateTextStyle": {
        "objectId": "shape_id",
        "textRange": {
          "type": "FIXED_RANGE",
          "startIndex": 10,
          "endIndex": 15
        },
        "style": {"link": {"url": "www.example.com"}},
        "fields": "link"
      }
    }
  ]
}
```

### Response
#### Success Response (200)
Returns an empty response body upon successful execution.

#### Response Example
```json
{}
```
```

--------------------------------

### Embed Linked Sheets Chart in Google Slides (Python)

Source: https://developers.google.com/workspace/slides/api/guides/add-chart_hl=id

This Python snippet embeds a chart from Google Sheets into a Google Slides presentation. The chart is linked, meaning it can be updated if the source data in Sheets changes. It requires the presentation ID, page ID, spreadsheet ID, and the chart ID from Sheets.

```python
from googleapiclient.errors import HttpError

def create_sheets_chart(presentation_id, page_id, spreadsheet_id, sheet_chart_id):
    # TODO(developer): Uncomment the following variables before running the sample.
    # presentation_id = "YOUR_PRESENTATION_ID"
    # page_id = "YOUR_PAGE_ID"
    # spreadsheet_id = "YOUR_SPREADSHEET_ID"
    # sheet_chart_id = "YOUR_SHEET_CHART_ID"

    slides_service = build("slides", "v1", credentials=credentials)

    requests = [
        {
            "createSheetsChart": {
                "objectId": sheet_chart_id,
                "spreadsheetId": spreadsheet_id,
                "chartId": sheet_chart_id,
                "linkingMode": "LINKED",
                "elementProperties": {
                    "pageObjectId": page_id,
                    "size": {
                        "height": {
                            "magnitude": 4000000,
                            "unit": "EMU",
                        },
                        "width": {
                            "magnitude": 4000000,
                            "unit": "EMU",
                        },
                    },
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": 100000,
                        "translateY": 100000,
                        "unit": "EMU",
                    },
                },
            }
        }
    ]

    # Execute the request.
    body = {"requests": requests}
    try:
        response = (
            slides_service.presentations()
            .batchUpdate(presentationId=presentation_id, body=body)
            .execute()
        )
        print(f"Added a linked Sheets chart with ID: {sheet_chart_id}")
        return response
    except HttpError as error:
        print(f"An error occurred: {error}")
        return error


if __name__ == "__main__":
    # Put the presentation_id, Page_id of slides
    # spreadsheet_id and sheet_chart_id to be submitted.
    create_sheets_chart(
        "10QnVUx1X2qHsL17WUidGpPh_SQhXYx40CgIxaKk8jU4",
        "FIRSTSLIDE",
        "17eqFZl_WK4WVixX8PjvjfLD77DraoFwMDXeiHB3dvuM",
        "1107320627",
    )

```