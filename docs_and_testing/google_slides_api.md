### Node.js Quickstart Setup and Execution

Source: https://developers.google.com/workspace/slides/api/quickstart/nodejs_hl=zh-tw

This section details the steps to set up your Node.js environment, install necessary libraries, configure the example code, and run the quickstart application to interact with the Google Slides API.

```APIDOC
## Setup Environment

### Enable API
Before using Google APIs, enable them in your Google Cloud project. You can enable one or more APIs in a single Google Cloud project.
* Enable the Google Slides API in the Google Cloud console.
  [Enable API](https://console.cloud.google.com/apis/library/slides.googleapis.com)

### Configure OAuth consent screen
If you are using a new Google Cloud project for this quickstart, configure the OAuth consent screen.
1. In the Google Cloud console, navigate to **OAuth consent screen**.
2. Under 'App information', enter an App name.
3. Select a User support email.
4. Click **Next**.
5. Under 'Scopes', select **Internal**.
6. Click **Next**.
7. Under 'Contact information', enter an email address.
8. Click **Next**.
9. Review the User Data Policy and select **I agree**.
10. Click **Continue**.
11. Click **Create**.

### Authorize Credentials for Desktop Application
To authenticate users and access user data in your application, create one or more OAuth 2.0 Client IDs.
1. Go to the Google Cloud console, navigate to **Credentials**.
2. Click **Create Credentials**.
3. Select **Desktop app** as the application type.
4. Enter a name for the credentials.
5. Click **Create**.
6. Save the downloaded JSON file as `credentials.json` and move it to your working directory.

## Install Client Libraries
* Install the libraries using npm:
```
npm install googleapis@105 @google-cloud/local-auth@2.1.0 --save
```

## Configure Sample
1. In your working directory, create a file named `index.js`.
2. Paste the following code into the file:

```javascript
import path from 'node:path';
import process from 'node:process';
import { authenticate } from '@google-cloud/local-auth';
import { google } from 'googleapis';

// The scope for reading presentations.
const SCOPES = ['https://www.googleapis.com/auth/presentations.readonly'];
// The path to the credentials file.
const CREDENTIALS_PATH = path.join(process.cwd(), 'credentials.json');

/**
 * Prints the number of slides and elements in a sample presentation.
 * @see https://docs.google.com/presentation/d/1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc/edit
 */
async function listSlides() {
  // Authenticate with Google and get an authorized client.
  const auth = await authenticate({
    scopes: SCOPES,
    keyfilePath: CREDENTIALS_PATH,
  });

  // Create a new Slides API client.
  const slidesApi = google.slides({ version: 'v1', auth });
  // Get the presentation data.
  const result = await slidesApi.presentations.get({
    presentationId: '1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc',
  });
  const slides = result.data.slides;
  if (!slides || slides.length === 0) {
    console.log('No slides found.');
    return;
  }
  // Print the number of slides.
  console.log('The presentation contains %s slides:', slides.length);
  // Print the number of elements in each slide.
  (result.data.slides ?? []).forEach((slide, i) => {
    console.log(
      `- Slide #${i + 1} contains ${slide?.pageElements?.length ?? 0} elements.`, 
    );
  });
}

await listSlides();
```

## Execute Sample
1. Run the example in your working directory:
```
node .
```

2. The first time you run the example, you will be prompted to authorize access:
    1. If you are not already logged into a Google Account, you will be prompted to log in. If you are logged into multiple accounts, select the one you want to use for authorization.
    2. Click **Accept**.
The Node.js application will execute and call the Google Slides API. The authorization information will be saved to the file system, so you won't be prompted to authorize the next time you run the example code.
```

--------------------------------

### Google Slides API Quickstart

Source: https://developers.google.com/workspace/slides/api/quickstart/go

This section covers the initial setup and a basic example of interacting with the Google Slides API using Go.

```APIDOC
## Google Slides API Quickstart

### Description
This quickstart demonstrates how to set up your Go environment and authenticate with the Google Slides API to perform basic operations, such as creating a new presentation.

### Method
N/A (This is a guide, not a specific endpoint)

### Endpoint
N/A (This is a guide, not a specific endpoint)

### Parameters
N/A

### Request Example
N/A

### Response
N/A
```

--------------------------------

### Ruby Client Library

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=zh-cn

Guide to getting started with the Google Slides API using the Ruby client library, including installation of the `google-api-client` gem.

```APIDOC
## Ruby Client Library

### Description
This page covers how to get started with the Google Slides API using the Ruby client library. For more details, refer to the getting started guide for making your first request.

### Installation
Install the `google-api-client` gem:
```bash
gem install google-api-client
```

Update to the latest version if already installed:
```bash
gem update -y google-api-client
```

Note: You might need to prefix these commands with `sudo` depending on your system.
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

### .NET Client Library Setup

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=es

Instructions for using the Google Slides API client library for .NET, including reference documentation and the developer's guide.

```APIDOC
## .NET Client Library

### Description
This page contains information for getting started with the Google Slides API using the Google API Client Library for .NET. For more information, consult the following documentation:

### Setup

Install the NuGet package:
```bash
Install-Package Google.Apis.Slides.v1
```

### Further Reading
- Explore the .NET reference documentation for the Google Slides API.
- Read the Google API Client Library for .NET developer's guide.
```

--------------------------------

### Java Client Library

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=zh-cn

Instructions for getting started with the Google Slides API using the Java client library. Includes Javadoc reference and developer guide.

```APIDOC
## Java Client Library

### Description
This page provides information on how to get started with the Google Slides API through the Java client library. For more details, refer to the following documentation:

* Browse the Javadoc reference documentation for the Google Slides API.
* Read the developer's guide for the Java client library for Google APIs.

### Setup
Add the necessary dependencies to your `pom.xml` (Maven) or `build.gradle` (Gradle) file. Refer to Maven Central Repository for available versions.
```

--------------------------------

### Slides API Quickstart Example (Java)

Source: https://developers.google.com/workspace/slides/api/quickstart/java_hl=ru

A foundational Java example demonstrating the setup for the Google Slides API Quickstart. This includes importing necessary Google API client libraries for authentication, HTTP transport, and JSON processing, preparing the application for user authorization.

```java
import com.google.api.client.auth.oauth2.Credential;
import com.google.api.client.extensions.java6.auth.oauth2.AuthorizationCodeInstalledApp;
import com.google.api.client.extensions.jetty.auth.oauth2.LocalServerReceiver;
import com.google.api.client.googleapis.auth.oauth2.GoogleAuthorizationCodeFlow;
import com.google.api.client.googleapis.auth.oauth2.GoogleClientSecrets;
import com.google.api.client.googleapis.javanet.GoogleNetHttpTransport;
import com.google.api.client.http.javanet.NetHttpTransport;
import com.google.api.client.json.JsonFactory;
```

--------------------------------

### Java Quickstart

Source: https://developers.google.com/workspace/slides/api/quickstart/java

A quickstart guide for using the Google Slides API with Java, enabling developers to get started quickly with common tasks.

```APIDOC
## Java Quickstart

### Description
This quickstart guide provides step-by-step instructions to help you get started with the Google Slides API using Java. It covers the necessary setup, authentication, and basic operations to interact with Google Slides presentations.

### Method
N/A (This is a guide, not a specific API endpoint)

### Endpoint
N/A

### Parameters
N/A

### Request Example
N/A

### Response
N/A

## Getting Started with Google Slides API in Java

This section details the process of setting up your Java environment and authenticating with the Google Slides API.

### 1. Set up your development environment

*   **Install Java Development Kit (JDK):** Ensure you have a compatible version of the JDK installed.
*   **Set up a Google Cloud project:** Create a new project or use an existing one in the Google Cloud Console.
*   **Enable the Google Slides API:** In your Google Cloud project, navigate to the API Library and enable the Google Slides API.
*   **Create credentials:** Generate OAuth 2.0 client IDs for your application. Choose the appropriate type (e.g., Desktop app, Web application) based on your use case.

### 2. Add Google API Client Libraries for Java

Include the necessary Google API client libraries in your project's build file (e.g., `pom.xml` for Maven or `build.gradle` for Gradle).

**Maven Example (`pom.xml`):**
```xml
<dependency>
    <groupId>com.google.apis</groupId>
    <artifactId>google-api-services-slides</artifactId>
    <version>v1-rev20230503-2.0.0</version>
</dependency>
<dependency>
    <groupId>com.google.auth</groupId>
    <artifactId>google-auth-library-oauth2-http</artifactId>
    <version>1.19.0</version>
</dependency>
```

### 3. Implement Authentication

Use the `GoogleAuthorizationCodeFlow` or similar classes to handle user authentication and authorization. You will need to specify the required scopes, such as `https://www.googleapis.com/auth/presentations`.

### 4. Make API Calls

Instantiate the `Slides` service and use it to perform operations like creating presentations, adding slides, and manipulating content.

**Example: Creating a presentation**
```java
// ... authentication code ...

Slides service = new Slides.Builder(httpTransport, jsonFactory, credential)
    .setApplicationName("Google-Slides-Java-Quickstart")
    .build();

Presentation presentation = new Presentation()
    .setTitle("My New Presentation");

Presentation createdPresentation = service.presentations().create(presentation).execute();

System.out.println("Created presentation ID: " + createdPresentation.getPresentationId());
```

### Further Steps

*   Explore other methods available in the Slides API to manage slides, shapes, text, images, and more.
*   Refer to the official Google Slides API reference documentation for detailed information on each method and parameter.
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

### Java Client Library Setup

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=es

Guidance on setting up the Google Slides API client library for Java, including Javadoc references and the developer's guide.

```APIDOC
## Java Client Library

### Description
This page provides information on getting started with the Google Slides API using the Google API Client Library for Java. Consult the documentation below for more details.

### Setup

**Maven**
Add the following to your `pom.xml`:
```xml
<dependency>
    <groupId>com.google.apis</groupId>
    <artifactId>google-api-services-slides</artifactId>
    <version>v1-revXXXXXXX</version>
</dependency>
```
(Replace `v1-revXXXXXXX` with the latest version available in the Maven Central repository.)

**Gradle**
Add the following to your `build.gradle`:
```gradle
compile 'com.google.apis:google-api-services-slides:v1-revXXXXXXX'
```
(Replace `v1-revXXXXXXX` with the latest version available in the Maven Central repository.)

### Further Reading
- Explore the Javadoc reference for the Google Slides API.
- Read the Google API Client Library for Java developer's guide.
```

--------------------------------

### Build and Run Google Slides API Quickstart (Shell)

Source: https://developers.google.com/workspace/slides/api/quickstart/go

This command-line instruction shows how to build and execute the Go quickstart application for the Google Slides API. It assumes you have Go installed and have downloaded the quickstart files. The command will initiate the application, which may prompt for OAuth 2.0 authorization on the first run.

```bash
go run quickstart.go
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

### Node.js Slides API Quickstart

Source: https://developers.google.com/workspace/slides/api/quickstart/nodejs_hl=zh-cn

This section details the steps to set up your environment, install the necessary client libraries, and configure your application to use the Google Slides API.

```APIDOC
## Setting up the Environment

### Enable the API
Before using Google APIs, you need to enable them in your Google Cloud project.

1. In the Google Cloud console, enable the **Google Slides API**.

### Configure the OAuth consent screen
If you are using a new Google Cloud project, configure the OAuth consent screen.

1. In the Google Cloud console, navigate to **Google Auth platform** > **Branding**.
2. Configure the **Application name** and **User support email**.
3. Select **Internal** for the audience.
4. Provide a contact **Email address** for notifications.
5. Accept the Google API Services User Data Policy.

### Authorize credentials for a desktop application
Create an OAuth 2.0 Client ID to authenticate end-users and access user data.

1. In the Google Cloud console, navigate to **Google Auth platform** > **Credentials**.
2. Click **Create Credentials** and select **Desktop app**.
3. Enter a name for your credentials.
4. Click **Create**.
5. Save the downloaded JSON file as `credentials.json` in your working directory.

## Install Client Libraries
Install the necessary libraries using npm:

```bash
npm install googleapis@105 @google-cloud/local-auth@2.1.0 --save
```

## Set up the Example
1. Create a file named `index.js` in your working directory.
2. Paste the following code into `index.js`:

```javascript
import path from 'node:path';
import process from 'node:process';
import { authenticate } from '@google-cloud/local-auth';
import { google } from 'googleapis';

// The scope for reading presentations.
const SCOPES = ['https://www.googleapis.com/auth/presentations.readonly'];
// The path to the credentials file.
const CREDENTIALS_PATH = path.join(process.cwd(), 'credentials.json');

/**
 * Prints the number of slides and elements in a sample presentation.
 * @see https://docs.google.com/presentation/d/1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc/edit
 */
async function listSlides() {
  // Authenticate with Google and get an authorized client.
  const auth = await authenticate({
    scopes: SCOPES,
    keyfilePath: CREDENTIALS_PATH,
  });

  // Create a new Slides API client.
  const slidesApi = google.slides({ version: 'v1', auth });
  // Get the presentation data.
  const result = await slidesApi.presentations.get({
    presentationId: '1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc',
  });
  const slides = result.data.slides;
  if (!slides || slides.length === 0) {
    console.log('No slides found.');
    return;
  }
  // Print the number of slides.
  console.log('The presentation contains %s slides:', slides.length);
  // Print the number of elements in each slide.
  (result.data.slides ?? []).forEach((slide, i) => {
    console.log(
      `- Slide #${i + 1} contains ${slide?.pageElements?.length ?? 0} elements.`,
    );
  });
}

await listSlides();
```

## Run the Example
1. Run the example from your working directory:

```bash
node .
```

2. The first time you run the example, you will be prompted to authorize access. Follow the on-screen instructions to log in to your Google account and grant permissions. Your authorization is stored locally, so subsequent runs will not require re-authorization.
```

--------------------------------

### Google Slides API Guides

Source: https://developers.google.com/workspace/slides/api/guides/merge

This section provides guides to help you get started with and effectively use the Google Slides API.

```APIDOC
## Google Slides API Guides

### Description
Guides to assist developers in understanding and utilizing the Google Slides API for various tasks.

### Method
All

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

### Google Slides API Guides Overview

Source: https://developers.google.com/workspace/slides/api/quickstart/javascript

Overview of the guides available for the Google Slides API.

```APIDOC
## Guides Overview

### Description
This section provides an overview of the guides available for the Google Slides API, helping developers understand how to use the API for various tasks.

### Method
N/A

### Endpoint
N/A

### Parameters
N/A

### Request Example
N/A

### Response
N/A

### Response Example
N/A
```

--------------------------------

### Go Client Library

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=zh-cn

Get the latest Go client library for the Google Slides API and read its developer guide.

```APIDOC
## Go Client Library

### Description
Get the latest Go client library for the Google Slides API and read its developer guide.

### Setup
Follow the instructions in the Go client library's developer guide for setup and usage.
```

--------------------------------

### JavaScript Quickstart Guide

Source: https://developers.google.com/workspace/slides/api/quickstart/javascript

A quickstart guide for using the Google Slides API with JavaScript.

```APIDOC
## JavaScript Quickstart

### Description
This quickstart guide demonstrates how to get started with the Google Slides API using JavaScript, enabling you to programmatically create and manage presentations.

### Method
N/A

### Endpoint
N/A

### Parameters
N/A

### Request Example
N/A

### Response
N/A

### Response Example
N/A
```

--------------------------------

### Go Client Library Installation

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=es

Instructions for obtaining and using the latest Google Slides API client library for Go.

```APIDOC
## Go Client Library

### Description
Get the latest Google Slides API client library for Go and refer to the client library developer's guide for usage instructions.

### Installation
[Link to download the Go client library]

### Further Reading
- Client library developer's guide
```

--------------------------------

### Install Google Client Library for Python

Source: https://developers.google.com/workspace/slides/api/quickstart/python_hl=tr

This command installs the necessary Google client libraries for Python to interact with Google APIs, including the Slides API. It ensures you have the latest versions of the API client, httplib2, and oauthlib.

```bash
pip install --upgrade google-api-python-client google-auth-httplib2 google-auth-oauthlib

```

--------------------------------

### Install Google Client Library for Python

Source: https://developers.google.com/workspace/slides/api/quickstart/python_hl=fa

Installs the necessary Google client libraries for Python, including google-api-python-client, google-auth-httplib2, and google-auth-oauthlib. These libraries are essential for interacting with Google APIs.

```bash
pip install --upgrade google-api-python-client google-auth-httplib2 google-auth-oauthlib
```

--------------------------------

### Start Local Web Server using npx

Source: https://developers.google.com/workspace/slides/api/quickstart/javascript_hl=fa

This command starts a local web server in the current directory using npx, which allows running npm package executables without installing them globally. The '-p 8000' flag specifies the port to run the server on.

```bash
npx http-server -p 8000
```

--------------------------------

### Run Python Sample - Command Line

Source: https://developers.google.com/workspace/slides/api/quickstart/python_hl=ko

This command executes the Python quickstart script from the terminal. It assumes the script is saved as 'quickstart.py' and requires Python 3 to be installed.

```bash
python3 quickstart.py

```

--------------------------------

### Objective-C Client Library

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=zh-cn

Get the latest Objective-C client library for the Google Slides API and read its developer guide.

```APIDOC
## Objective-C Client Library

### Description
Get the latest Objective-C client library for the Google Slides API and read its developer guide.
```

--------------------------------

### PHP Client Library

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=zh-cn

Get the latest PHP client library for the Google Slides API and read its developer guide.

```APIDOC
## PHP Client Library

### Description
Get the latest PHP client library for the Google Slides API and read its developer guide.
```

--------------------------------

### .NET Client Library

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=zh-cn

Information on using the .NET client library for the Google Slides API, including reference documentation and a developer guide.

```APIDOC
## .NET Client Library

### Description
This page covers how to get started with the Google Slides API using the .NET client library. For more details, refer to the following documentation:

* Browse the .NET reference documentation for the Google Slides API.
* Read the developer's guide for the .NET client library for Google APIs.

### Installation
Install the NuGet package: `Google.Apis`.
```

--------------------------------

### Google Slides API Overview

Source: https://developers.google.com/workspace/slides/api/quickstart/nodejs

This section provides an overview of the Google Slides API, its capabilities, and how to get started.

```APIDOC
## Google Slides API Overview

### Description

This document provides an introduction to the Google Slides API, detailing its functionalities and guiding users through the initial setup process for development.

### Method

N/A (Overview)

### Endpoint

N/A (Overview)

### Parameters

N/A (Overview)

### Request Body

N/A (Overview)

### Request Example

N/A (Overview)

### Response

N/A (Overview)

### Response Example

N/A (Overview)
```

--------------------------------

### Set up the Sample HTML File

Source: https://developers.google.com/workspace/slides/api/quickstart/javascript

Instructions for creating an index.html file and pasting sample code into it to set up the quickstart sample.

```APIDOC
## Set up the sample

To get started, create a sample HTML file for your application.

### Steps:
1. In your working directory, create a file named `index.html`.
2. Paste the following sample code into the `index.html` file:
```

--------------------------------

### Slides API Quickstart Java Code

Source: https://developers.google.com/workspace/slides/api/quickstart/java

This Java code snippet demonstrates the initial setup for the Google Slides API quickstart. It includes necessary import statements for authentication and API client extensions. This code is part of the main Java file that will interact with the Slides API.

```java
import com.google.api.client.auth.oauth2.Credential;
import com.google.api.client.extensions.java6.auth.oauth2.AuthorizationCodeInstalledApp;
import com.google.api.client.extensions.jetty.auth.oauth2.LocalServerReceiver;
import com.google.api.client.googleapis.auth.oauth2.GoogleAuthorizationCodeFlow;

```

--------------------------------

### Node.js Quickstart for Google Slides API

Source: https://developers.google.com/workspace/slides/api/quickstart/nodejs

A quickstart guide for integrating the Google Slides API using Node.js.

```APIDOC
## Node.js Quickstart for Google Slides API

### Description

This guide walks you through setting up a Node.js environment to quickly start using the Google Slides API. It covers authentication and basic operations.

### Method

N/A (Quickstart Guide)

### Endpoint

N/A (Quickstart Guide)

### Parameters

N/A (Quickstart Guide)

### Request Body

N/A (Quickstart Guide)

### Request Example

N/A (Quickstart Guide)

### Response

N/A (Quickstart Guide)

### Response Example

N/A (Quickstart Guide)
```

--------------------------------

### Node.js Client Library

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=zh-cn

Get the latest Node.js client library for the Google Slides API and read its developer guide.

```APIDOC
## Node.js Client Library

### Description
Get the latest Node.js client library for the Google Slides API and read its developer guide.
```

--------------------------------

### Gradle Command to Run Java Application

Source: https://developers.google.com/workspace/slides/api/quickstart/java_hl=tr

This command is used to execute the Java application, specifically the quickstart for the Google Slides API, using Gradle. It will compile and run the main class defined in the `build.gradle` file. This is the primary way to launch the application after setup.

```bash
gradle run
```

--------------------------------

### .NET Client Library

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=es-419

Information on getting started with the Google Slides API using the Google API Client Library for .NET, with links to reference documentation and the developer's guide.

```APIDOC
## .NET Client Library

### Description
Get started with the Google Slides API using the Google API Client Library for .NET. Explore the .NET reference documentation and the client library developer's guide for more details.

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

### Manually Install Google Slides API Python Client

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=de

This sequence of commands outlines the manual installation process for the Google Slides API client library for Python. It involves downloading the library, extracting the code, and running the setup script.

```bash
python setup.py install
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

### PHP Client Library Installation

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=es

Instructions for obtaining the latest Google Slides API client library for PHP.

```APIDOC
## PHP Client Library

### Description
Obtain the latest Google Slides API client library for PHP and consult the client library developer's guide for usage.

### Installation
[Link to download the PHP client library]

### Further Reading
- Client library developer's guide
```

--------------------------------

### Objective-C Client Library Installation

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=es

Instructions for obtaining the latest Google Slides API client library for Objective-C.

```APIDOC
## Objective-C Client Library

### Description
Get the latest Google Slides API client library for Objective-C and refer to the client library developer's guide for instructions.

### Installation
[Link to download the Objective-C client library]

### Further Reading
- Client library developer's guide
```

--------------------------------

### Install HTTP Server using npm

Source: https://developers.google.com/workspace/slides/api/quickstart/javascript_hl=fa

This command installs the 'http-server' package globally using npm. This package is a simple command-line HTTP server, often used for local development and testing of web applications.

```bash
npm install http-server
```

--------------------------------

### Run Node.js Example

Source: https://developers.google.com/workspace/slides/api/quickstart/nodejs_hl=zh-tw

Executes the Node.js script from the command line. The first execution will prompt for user authorization to access Google Slides data.

```bash
node .

```

--------------------------------

### Google Slides API Samples

Source: https://developers.google.com/workspace/slides/api/guides/batch

Explore code samples to get started quickly with the Google Slides API. These samples demonstrate common use cases and provide practical examples for developers.

```APIDOC
## Google Slides API Samples

### Description
Explore code samples to get started quickly with the Google Slides API. These samples demonstrate common use cases and provide practical examples for developers.

### Endpoint
N/A (Samples Index)

### Parameters
N/A

### Request Example
N/A

### Response
N/A
```

--------------------------------

### Go code for Google Slides API Quickstart

Source: https://developers.google.com/workspace/slides/api/quickstart/go

This Go code snippet demonstrates a basic quickstart for the Google Slides API. It includes setting up authentication using OAuth 2.0 and making an initial API call, likely to list presentations. Ensure you have a 'credentials.json' file in the same directory.

```go
package main

import (
	"context"
	"encoding/json"
	"fmt"
	"log"
	"net/http"
	"os"

	"golang.org/x/oauth2"
	"golang.org/x/oauth2/google"
	"google.golang.org/api/option"
	"google.golang.org/api/slides/v1"
)

func main() {
	ctx := context.Background()

	// The file token.json stores the user's access and refresh tokens, and is
	// created automatically when the authorization flow completes for the first
	// time.

	tokFile := "token.json"
	credentialsFile := "credentials.json"

	client, err := getClient(ctx, tokFile, credentialsFile)
	if err != nil {
		log.Fatalf("Unable to retrieve Slides client: %v", err)
	}

	ssrv, err := slides.NewService(ctx, option.WithHTTPClient(client))
	if err != nil {
		log.Fatalf("Unable to retrieve Slides client: %v", err)
	}

	// List the presentations the user has access to.
	resp, err := ssrv.Presentations.List().Context(ctx).Do()
	if err != nil {
		log.Fatalf("Unable to list presentations: %v", err)
	}

	if len(resp.Presentations) > 0 {
		fmt.Println("Presentations:")
		for _, p := range resp.Presentations {
			fmt.Printf("%s (%s)\n", p.Name, p.PresentationId)
		}
	} else {
		fmt.Println("No presentations found.")
	}
}

// getClient uses a locally stored token.json to create a valid OAuth 2.0 client.

// If there's no valid token found, it will prompt the user to authorize the app.
// The scopes argument will be a slice of the scopes you want to grant to the app.

func getClient(ctx context.Context, tokFile, credentialsFile string, scopes ...string) (*http.Client, error) {
	// The file token.json stores the user's access and refresh tokens, and is

	// created automatically when the authorization flow completes for the first

	// time.

	tok, err := os.ReadFile(tokFile)
	if err != nil {
		tok, err = generateToken(ctx, tokFile, credentialsFile, scopes...)
		if err != nil {
			return nil, fmt.Errorf("unable to generate token file: %w", err)
		}
	}
	token := &oauth2.Token{}
	if err := json.Unmarshal(tok, token); err != nil {
		return nil, fmt.Errorf("unable to unmarshal token: %w", err)
	}

	return getOauth2Config(ctx, credentialsFile, scopes...).TokenSource(ctx, token), nil
}

// generateToken generates a token and saves it to a file.
func generateToken(ctx context.Context, tokFile, credentialsFile string, scopes ...string) ([]byte, error) {
	usr, err := os. própriasUser("")
	if err != nil {
		log.Println(err)
		return nil, err
	}
	tok := &oauth2.Token{}

	client := getOauth2Config(ctx, credentialsFile, scopes...).Password(usr.Username, "password").TokenSource(ctx, tok).Client(ctx)

	response, err := client.Get("https://www.googleapis.com/drive/v3/files?q=mimeType='application/vnd.google-apps.folder'")
	if err != nil {
		log.Fatalf("Unable to retrieve Drive client: %v", err)
	}
	defer response.Body.Close()

	bodyBytes, err := io.ReadAll(response.Body)
	if err != nil {
		log.Fatalf("Unable to read response body: %v", err)
	}
	bodyString := string(bodyBytes)
	fmt.Println(bodyString)

	return nil, nil // Placeholder, actual token generation needed here
}

// getOauth2Config creates an OAuth2 config.
func getOauth2Config(ctx context.Context, credentialsFile string, scopes ...string) *oauth2.Config {
	credentials, err := os.ReadFile(credentialsFile)
	if err != nil {
		log.Fatalf("Unable to read client secret file: %v", err)
	}

	// If modifying these scopes, delete your previously saved token.json.

	config, err := google.ConfigFromJSON(credentials, scopes...)
	if err != nil {
		log.Fatalf("Unable to parse client secret file to config: %v", err)
	}
	return config
}

```

--------------------------------

### Java Client Library

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=es-419

Information on getting started with the Google Slides API using the Google API Client Library for Java, with links to Javadoc and the developer's guide.

```APIDOC
## Java Client Library

### Description
Get started with the Google Slides API using the Google API Client Library for Java. Explore Javadoc and the client library developer's guide for more details.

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

### JavaScript Client Library

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=zh-cn

Read the developer guide for the JavaScript client library.

```APIDOC
## JavaScript Client Library

### Description
Read the developer guide for the JavaScript client library.
```

--------------------------------

### Google Apps Script Quickstart

Source: https://developers.google.com/workspace/slides/api/quickstart/apps-script

This section provides a quickstart guide for using Google Apps Script with the Google Slides API to automate presentation tasks.

```APIDOC
## Google Apps Script Quickstart

### Description
This guide helps you get started with the Google Slides API using Google Apps Script. It covers the basic steps to authenticate and make your first API call to create or modify a presentation.

### Method
N/A (Apps Script execution)

### Endpoint
N/A (Apps Script execution)

### Parameters
N/A

### Request Example
```javascript
function createSlide() {
  var presentation = SlidesApp.create('My New Presentation');
  presentation.appendSlide();
  Logger.log('Created presentation with ID: ' + presentation.getId());
}
```

### Response
#### Success Response (Execution)
- **Execution Result**: The script will log the ID of the newly created presentation.

#### Response Example
```
Created presentation with ID: [PRESENTATION_ID]
```
```

--------------------------------

### Guides Overview

Source: https://developers.google.com/workspace/slides/api/guides/transform

Provides an overview of the available guides for the Google Slides API, helping developers understand the capabilities and starting points for integration.

```APIDOC
## Google Slides API Guides

### Description
This section provides guides to help you integrate with the Google Slides API. Learn how to create, read, update, and delete presentations, manage slides, and manipulate page elements.

### Method
N/A (Informational)

### Endpoint
N/A

### Parameters
N/A

### Request Example
N/A

### Response
N/A

## Guides

### Overview
This guide provides an introduction to the Google Slides API and its core functionalities.

### Size and position page elements
This guide explains how to size and position various page elements within a Google Slides presentation using the API.
```

--------------------------------

### Node.js Client Library Installation

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=es

Instructions for obtaining the latest Google Slides API client library for Node.js.

```APIDOC
## Node.js Client Library

### Description
Obtain the latest Google Slides API client library for Node.js and consult the client library developer's guide for usage.

### Installation
[Link to download the Node.js client library]

### Further Reading
- Client library developer's guide
```

--------------------------------

### Slides API Operations (Example: List Presentations)

Source: https://developers.google.com/workspace/slides/api/quickstart/javascript_hl=ru

An example JavaScript function demonstrating how to list presentations using the Google Slides API after successful authentication.

```APIDOC
## List Slides Presentation

### Description
This asynchronous function, `listSlides`, is called after successful authentication. It uses the `gapi.client.slides.presentations.get` method to retrieve details about a presentation.

### Method
GET (via gapi client library)

### Endpoint
`https://slides.googleapis.com/v1/presentations/{presentationId}`

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to retrieve.

#### Query Parameters
N/A

#### Request Body
N/A

### Request Example
```javascript
async function listSlides() {
  let response;
  try {
    response = await gapi.client.slides.presentations.get({
      presentationId: 'YOUR_PRESENTATION_ID' // Replace with actual ID
    });
    // Process the response
    console.log(response.result);
  } catch (err) {
    document.getElementById('content').innerText = err.message;
    return;
  }
}
```

### Response
#### Success Response (200)
- **presentation** (object) - Contains details about the presentation.
  - **presentationId** (string) - The ID of the presentation.
  - **title** (string) - The title of the presentation.
  - **slides** (array) - An array of slide objects.

#### Response Example
```json
{
  "presentationId": "1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc",
  "title": "Example Presentation",
  "slides": [
    {
      "pageId": "g1234567890",
      "pageType": "SLIDE",
      "slideProperties": {
        "pageNumber": 1
      }
    }
  ]
}
```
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

### Initialize Go Module and Get Libraries

Source: https://developers.google.com/workspace/slides/api/quickstart/go_hl=zh-tw

Initializes a new Go module and fetches the necessary Google Slides API client library and OAuth2.0 packages. This is a prerequisite for making authenticated API calls.

```bash
go mod init quickstart
go get google.golang.org/api/slides/v1
go get golang.org/x/oauth2/google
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

### Client Libraries Overview

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=zh-cn

The Google Slides API is built on HTTP and JSON, allowing any standard HTTP client to make requests. However, Google API client libraries offer better language integration, security, and support for authenticated calls. Choose your preferred programming language to get started.

```APIDOC
## Client Libraries Overview

### Description
The Google Slides API is built on HTTP and JSON, allowing any standard HTTP client to make requests. However, Google API client libraries offer better language integration, security, and support for authenticated calls. Choose your preferred programming language to get started.

### Supported Languages
* Go
* Java
* JavaScript
* .NET
* Node.js
* Objective-C
* PHP
* Python
* Ruby
```

--------------------------------

### Run Python Quickstart Script

Source: https://developers.google.com/workspace/slides/api/quickstart/python_hl=fa

Executes the Python quickstart script 'quickstart.py' using the python3 interpreter. This command initiates the Google Slides API interaction after the script has been configured.

```bash
python3 quickstart.py
```

--------------------------------

### Java Quickstart for Google Slides API

Source: https://developers.google.com/workspace/slides/api/quickstart/java

This snippet demonstrates how to set up and run a basic Java application to interact with the Google Slides API. It covers authentication using OAuth 2.0 and making a sample API call. Ensure you have the Google Cloud SDK and Java Development Kit (JDK) installed.

```java
/**
 * Demonstrates basic usage of the Slides API.
 *
 * @param presentationId The ID of the presentation to retrieve.
 * @throws IOException If an API error occurs.
 */
public void listSlides(String presentationId) throws IOException {
    // Build a new list
    List<Request> requests = new ArrayList<>();
    // Add requests to the list.
    // Example: requests.add(Request.newBuilder().setCreateSlide(CreateSlideRequest.newBuilder().build()));

    // Call the Slides API to create a batch update request.
    BatchUpdatePresentationRequest body = BatchUpdatePresentationRequest.newBuilder()
        .addAllRequests(requests)
        .build();

    // The Slides API
    Slides service = getSlidesService(); // Assumes this method is implemented to return an authenticated Slides service object
    BatchUpdatePresentationResponse response = service.presentations().batchUpdate(presentationId, body).execute();
    System.out.println(response);
}

// Placeholder for the actual Slides service creation method
private Slides getSlidesService() throws IOException {
    // This method should handle OAuth 2.0 authentication and return an authorized Slides service object.
    // For example, using Google Client Libraries for Java.
    // NetHttpTransport HTTP_TRANSPORT = GoogleNetHttpTransport.newSslTransport();
    // GoogleCredentials credentials = GoogleCredentials.getApplicationDefault()
    //     .createScoped(SlidesService.SCOPES);
    // return new Slides.Builder(HTTP_TRANSPORT, JSON_FACTORY, new HttpCredentialsAdapter(credentials))
    //     .setApplicationName(APPLICATION_NAME)
    //     .build();
    throw new UnsupportedOperationException("Slides service creation not implemented.");
}
```

--------------------------------

### Install http-server Package

Source: https://developers.google.com/workspace/slides/api/quickstart/javascript_hl=it

This command installs the http-server package, which is a simple, zero-configuration command-line http server. It is used to serve the sample application locally.

```bash
npm install http-server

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

### Get Go client libraries for Google Slides API

Source: https://developers.google.com/workspace/slides/api/quickstart/go

This command fetches the necessary Go client libraries for interacting with the Google Slides API and handling OAuth 2.0 authentication. These libraries are essential for making API requests.

```bash
go get google.golang.org/api/slides/v1
go get golang.org/x/oauth2/google

```

--------------------------------

### HTML for Slides API Quickstart

Source: https://developers.google.com/workspace/slides/api/quickstart/javascript

This HTML file serves as the basic structure for a web application that will interact with the Google Slides API. It includes necessary meta tags and a placeholder for the main content or scripts that will handle API calls. No specific dependencies are mentioned, and it's intended to be a client-side setup.

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Google Slides API Quickstart</title>
  <style>
    .filepath {
      color: #fff;
      margin: 6px;
      max-width: calc(100% - 160px); /* Give at least 160px for the "View on GitHub" button. */
      text-overflow: ellipsis;
      text-shadow: rgba(0,0,0,0.1) 1px 1px;
      overflow: hidden;
    }
    .github-docwidget-gitinclude-code .prettyprint {
      margin: 0;
    }
    .view-on-github {
      text-shadow: rgba(12,12,12,0.1) 1px 1px;
    }
  </style>
</head>
<body>
  <!-- Content will be loaded here -->
  <div class="github-docwidget-include" style="border-bottom: 0; border-radius: 3px 3px 0 0; padding: 4px; background-color: #f4b400;">
    <div class="filepath" style="text-align: left; float: left;">slides/quickstart/index.html</div>
  </div>
</body>
</html>
```

--------------------------------

### Google Slides API - Prepare Workspace (Go)

Source: https://developers.google.com/workspace/slides/api/quickstart/go_hl=zh-tw

Set up your Go development environment by creating a working directory, initializing a Go module, and fetching the necessary Google Slides API and OAuth2.0 client libraries.

```APIDOC
## Prepare Workspace (Go)

### Description
Set up your Go project environment, including creating a directory, initializing the module, and downloading required Go packages for the Google Slides API.

### Method
N/A (Command Line)

### Endpoint
N/A

### Parameters
N/A

### Request Example
N/A

### Response
N/A

**Commands:**
1. Create a working directory:
```bash
mkdir quickstart
```
2. Change to the working directory:
```bash
cd quickstart
```
3. Initialize a new module:
```bash
go mod init quickstart
```
4. Get the Google Slides API Go client library and the OAuth2.0 package:
```bash
go get google.golang.org/api/slides/v1
go get golang.org/x/oauth2/google
```
```

--------------------------------

### Google Slides API Overview

Source: https://developers.google.com/workspace/slides/api/guides/performance

Provides an overview of the Google Slides API, its capabilities, and how to get started.

```APIDOC
## Overview

Provides an overview of the Google Slides API, its capabilities, and how to get started.

### Endpoint

N/A (Overview page)

### Parameters

N/A

### Request Example

N/A

### Response

N/A
```

--------------------------------

### Node.js Quickstart Example

Source: https://developers.google.com/workspace/slides/api/quickstart/nodejs_hl=vi

A sample Node.js script to authenticate and list slides from a Google Slides presentation.

```APIDOC
## Node.js Quickstart Example

### Description
This example demonstrates how to set up a Node.js application to authenticate using OAuth 2.0 and retrieve information about slides from a Google Slides presentation.

### Setup
1. Create a file named `index.js` in your working directory.
2. Paste the following code into `index.js`:

```javascript
import path from 'node:path';
import process from 'node:process';
import { authenticate } from '@google-cloud/local-auth';
import { google } from 'googleapis';

// The scope for reading presentations.
const SCOPES = ['https://www.googleapis.com/auth/presentations.readonly'];
// The path to the credentials file.
const CREDENTIALS_PATH = path.join(process.cwd(), 'credentials.json');

/**
 * Prints the number of slides and elements in a sample presentation.
 * @see https://docs.google.com/presentation/d/1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc/edit
 */
async function listSlides() {
  // Authenticate with Google and get an authorized client.
  const auth = await authenticate({
    scopes: SCOPES,
    keyfilePath: CREDENTIALS_PATH,
  });

  // Create a new Slides API client.
  const slidesApi = google.slides({ version: 'v1', auth });
  // Get the presentation data.
  const result = await slidesApi.presentations.get({
    presentationId: '1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc',
  });
  const slides = result.data.slides;
  if (!slides || slides.length === 0) {
    console.log('No slides found.');
    return;
  }
  // Print the number of slides.
  console.log('The presentation contains %s slides:', slides.length);
  // Print the number of elements in each slide.
  (result.data.slides ?? []).forEach((slide, i) => {
    console.log(
      `- Slide #${i + 1} contains ${slide?.pageElements?.length ?? 0}} elements.`,
    );
  });
}
await listSlides();
```

### Running the Sample
1. Execute the sample script from your terminal:

   ```bash
   node .
   ```

2. On the first run, you will be prompted to authorize access:
   1. If you are not logged into a Google Account, sign in when prompted. If you are logged into multiple accounts, select one for authorization.
   2. Click **Accept**.

Your Node.js application will now run and call the Google Slides API. Authorization information is stored locally, so subsequent runs will not require re-authorization.
```

--------------------------------

### Authenticate and Get Slides API Client (Go)

Source: https://developers.google.com/workspace/slides/api/quickstart/go_hl=ru

This snippet demonstrates how to authenticate with Google OAuth 2.0 using a credentials file and obtain a client for the Slides API. It reads credentials from 'credentials.json', configures the OAuth client with specified scopes, and returns an authenticated HTTP client. Ensure you have 'credentials.json' and necessary Go modules installed.

```go
package main

import (
	"context"
	"log"
	"os"

	"golang.org/x/oauth2"
)

func main() {
	ctx := context.Background()
	b, err := os.ReadFile("credentials.json")
	if err != nil {
		log.Fatalf("Unable to read client secret file: %v", err)
	}

	// If modifying these scopes, delete your previously saved token.json.
	config, err := google.ConfigFromJSON(b, "https://www.googleapis.com/auth/presentations.readonly")
	if err != nil {
		log.Fatalf("Unable to parse client secret file to config: %v", err)
	}
	client := getClient(config)

	// Use the client to interact with the Slides API
	// For example: service, err := slides.New(client)
}

// getClient assumes a getClient function is defined elsewhere to handle token retrieval and refresh.
```

--------------------------------

### Gradle Command to Run Java Quickstart

Source: https://developers.google.com/workspace/slides/api/quickstart/java_hl=es-419

Este snippet muestra el comando de Gradle utilizado para ejecutar la aplicación Java de quickstart de la API de Google Slides. Al ejecutar este comando, se compila y ejecuta el código Java, iniciando el proceso de autorización si es la primera vez.

```bash
gradle run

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

### Authorize Installed Application with Local Server Receiver (Java)

Source: https://developers.google.com/workspace/slides/api/quickstart/java

This Java code snippet demonstrates authorizing an installed application using the Google Slides API. It sets up a local server receiver on port 8888 to handle the authorization code flow and then authorizes the user.

```java
LocalServerReceiver receiver = new LocalServerReceiver.Builder().setPort(8888).build();
return new AuthorizationCodeInstalledApp(flow, receiver).authorize("user");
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

### Initialize Java Project Structure

Source: https://developers.google.com/workspace/slides/api/quickstart/java_hl=zh-cn

Initializes a new basic Java project using Gradle and creates the necessary directory structure for source files and resources. This sets up the foundation for the Google Slides API application.

```bash
gradle init --type basic
mkdir -p src/main/java src/main/resources 

```

--------------------------------

### Batch Update Example

Source: https://developers.google.com/workspace/slides/api/guides/batch_hl=bn

Code samples demonstrating the use of batching with the Slides API.

```APIDOC
## Examples

The following code samples show the use of batching with the Slides API.
```

--------------------------------

### JavaScript Client Library Usage

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=es

Information on using the Google Slides API client library for JavaScript.

```APIDOC
## JavaScript Client Library

### Description
Refer to the client library developer's guide for instructions on using the Google Slides API client library for JavaScript.

### Further Reading
- Client library developer's guide
```

--------------------------------

### Get Element Size and Transform using Google Slides UI

Source: https://developers.google.com/workspace/slides/api/concepts/transforms_hl=zh-tw

This method allows you to simplify the specification of transformations and sizing for page elements. First, create the element using the Slides UI, then adjust its position and scale visually. Finally, use the `get` method to retrieve the element's size and transform properties. This provides a starting point for manipulating elements, with the rest of the guide detailing the underlying calculations.

```plaintext
1. Create page elements using the Slides UI.
2. Adjust position and scale using the Google Slides UI.
3. Read the element's size and transform using the get method.
```

--------------------------------

### Google Slides API Quickstart

Source: https://developers.google.com/workspace/slides/api/quickstart/apps-script_hl=hi

This section details the steps to create, configure, and run a Google Apps Script that utilizes the Google Slides API. It includes enabling the API, writing the script, and handling authorization.

```APIDOC
## Google Apps Script Quickstart

### Description
This quickstart demonstrates how to create and run a Google Apps Script that sends requests to the Google Slides API. It covers environment configuration, script creation, and execution.

### Method
N/A (Client-side script execution)

### Endpoint
N/A (Utilizes Google Apps Script services and Google Slides API)

### Parameters
#### Path Parameters
None

#### Query Parameters
None

#### Request Body
None

### Request Example
```javascript
/**
 * Creates a Slides API service object and logs the number of slides and
 * elements in a sample presentation: 
 * https://docs.google.com/presentation/d/1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc/edit
 */
function logSlidesAndElements() {
  const presentationId = '1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc';
  try {
    // Gets the specified presentation using presentationId
    const presentation = Slides.Presentations.get(presentationId);
    const slides = presentation.slides;
    // Print the number of slides and elements in presentation
    console.log('The presentation contains %s slides:', slides.length);
    for ( let i = 0; i < slides.length; i++) {
      console.log('- Slide # %s contains %s elements.', i + 1, slides[i].pageElements.length);
    }
  } catch (err) {
    // TODO (developer) - Handle  Presentation.get() exception from Slides API
    console.log('Failed to found Presentation with error %s', err.message);
  }
}
```

### Response
#### Success Response (Console Output)
- **Slides Count** (number) - The total number of slides in the presentation.
- **Elements per Slide** (number) - The number of elements on each slide.

#### Response Example (Console Log)
```
The presentation contains 3 slides:
- Slide # 1 contains 5 elements.
- Slide # 2 contains 7 elements.
- Slide # 3 contains 2 elements.
```

### Error Handling
- **Presentation Not Found**: If the specified `presentationId` does not exist or is inaccessible, an error message will be logged to the console.
- **API Errors**: General errors from the Slides API will be caught and logged.
```

--------------------------------

### Create a working directory with Go

Source: https://developers.google.com/workspace/slides/api/quickstart/go

This snippet demonstrates how to create a new directory for your Go project. This is the first step in organizing your project files.

```bash
mkdir quickstart

```

--------------------------------

### Start Local Web Server

Source: https://developers.google.com/workspace/slides/api/quickstart/javascript_hl=it

This command starts a local web server on port 8000 using npx. This server will host the sample application, allowing it to be accessed via a web browser at http://localhost:8000.

```bash
npx http-server -p 8000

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

### Initialize a Go module

Source: https://developers.google.com/workspace/slides/api/quickstart/go

This command initializes a new Go module in the current directory. It creates a go.mod file to manage project dependencies.

```bash
go mod init quickstart

```

--------------------------------

### HTML and JavaScript for Google Slides API Quickstart

Source: https://developers.google.com/workspace/slides/api/quickstart/javascript_hl=zh-cn

This HTML file includes JavaScript to demonstrate the Google Slides API quickstart. It handles user authentication, sign-out, and displays presentation information. Key dependencies include the Google API client library and Google Identity Services. It requires configuration with a CLIENT_ID and API_KEY.

```html
<!DOCTYPE html>
<html>
  <head>
    <title>Slides API Quickstart</title>
    <meta charset="utf-8" />
  </head>
  <body>
    <p>Slides API Quickstart</p>

    <!--Add buttons to initiate auth sequence and sign out-->
    <button id="authorize_button" onclick="handleAuthClick()">Authorize</button>
    <button id="signout_button" onclick="handleSignoutClick()">Sign Out</button>

    <pre id="content" style="white-space: pre-wrap;"></pre>

    <script type="text/javascript">
      /* exported gapiLoaded */
      /* exported gisLoaded */
      /* exported handleAuthClick */
      /* exported handleSignoutClick */

      // TODO(developer): Set to client ID and API key from the Developer Console
      const CLIENT_ID = '<YOUR_CLIENT_ID>';
      const API_KEY = '<YOUR_API_KEY>';

      // Discovery doc URL for APIs used by the quickstart
      const DISCOVERY_DOC = 'https://slides.googleapis.com/$discovery/rest?version=v1';

      // Authorization scopes required by the API; multiple scopes can be
      // included, separated by spaces.
      const SCOPES = 'https://www.googleapis.com/auth/presentations.readonly';

      let tokenClient;
      let gapiInited = false;
      let gisInited = false;

      document.getElementById('authorize_button').style.visibility = 'hidden';
      document.getElementById('signout_button').style.visibility = 'hidden';

      /**
       * Callback after api.js is loaded.
       */
      function gapiLoaded() {
        gapi.load('client', initializeGapiClient);
      }

      /**
       * Callback after the API client is loaded. Loads the
       * discovery doc to initialize the API.
       */
      async function initializeGapiClient() {
        await gapi.client.init({
          apiKey: API_KEY,
          discoveryDocs: [DISCOVERY_DOC],
        });
        gapiInited = true;
        maybeEnableButtons();
      }

      /**
       * Callback after Google Identity Services are loaded.
       */
      function gisLoaded() {
        tokenClient = google.accounts.oauth2.initTokenClient({
          client_id: CLIENT_ID,
          scope: SCOPES,
          callback: '', // defined later
        });
        gisInited = true;
        maybeEnableButtons();
      }

      /**
       * Enables user interaction after all libraries are loaded.
       */
      function maybeEnableButtons() {
        if (gapiInited && gisInited) {
          document.getElementById('authorize_button').style.visibility = 'visible';
        }
      }

      /**
       *  Sign in the user upon button click.
       */
      function handleAuthClick() {
        tokenClient.callback = async (resp) => {
          if (resp.error !== undefined) {
            throw (resp);
          }
          document.getElementById('signout_button').style.visibility = 'visible';
          document.getElementById('authorize_button').innerText = 'Refresh';
          await listSlides();
        };

        if (gapi.client.getToken() === null) {
          // Prompt the user to select a Google Account and ask for consent to share their data
          // when establishing a new session.
          tokenClient.requestAccessToken({prompt: 'consent'});
        } else {
          // Skip display of account chooser and consent dialog for an existing session.
          tokenClient.requestAccessToken({prompt: ''});
        }
      }

      /**
       *  Sign out the user upon button click.
       */
      function handleSignoutClick() {
        const token = gapi.client.getToken();
        if (token !== null) {
          google.accounts.oauth2.revoke(token.access_token);
          gapi.client.setToken('');
          document.getElementById('content').innerText = '';
          document.getElementById('authorize_button').innerText = 'Authorize';
          document.getElementById('signout_button').style.visibility = 'hidden';
        }
      }

      /**
       * Prints the number of slides and elements in a sample presentation:
       * https://docs.google.com/presentation/d/1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc/edit
       */
      async function listSlides() {
        let response;
        try {
          response = await gapi.client.slides.presentations.get({
            presentationId: '1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc',
          });
        } catch (err) {
          document.getElementById('content').innerText = err.message;
          return;
        }
        const presentation = response.result;
        if (!presentation || !presentation.slides || presentation.slides.length == 0) {
          document.getElementById('content').innerText = 'No slides found.';
          return;
        }
        // Flatten to string to display
        const output = presentation.slides.reduce(
            (str, slide, index) => {
              const numElements = slide.pageElements.length;
              return str + `Slide ${index + 1} has ${numElements} element(s).\n`;
            },
            ''
        );
        document.getElementById('content').innerText = output;
      }
    </script>
    <script async defer src="https://apis.google.com/js/api.js" onload="gapiLoaded()"> </script>
    <script async defer src="https://accounts.google.com/gsi/client" onload="gisLoaded()"> </script>
  </body>
</html>
```

--------------------------------

### Ruby Client Library Installation

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=zh-tw

Instructions for installing the Google API client library for Ruby using RubyGems.

```APIDOC
## Ruby Client Library

### Description

This section covers getting started with the Google Slides API using the Google API client library for Ruby. Refer to the getting started guide for details.

### Installing the `google-api-client` Gem

If you haven't installed the library before:

```bash
gem install google-api-client
```

If you have it installed, update to the latest version:

```bash
gem update -y google-api-client
```

*(Note: You might need to prefix these commands with `sudo` depending on your system.)*

### Getting Started

Refer to the getting started guide for instructions on making your first request.

### Further Reading

- [Getting Started with the Google API Client Library for Ruby](link_to_ruby_guide)
```

--------------------------------

### Run Go Quickstart Application

Source: https://developers.google.com/workspace/slides/api/quickstart/go_hl=zh-cn

This command builds and runs the Go quickstart application. The first execution will prompt for user authorization to access Google Slides data. Subsequent runs will use stored credentials.

```shell
go run quickstart.go

```

--------------------------------

### .NET Client Library Installation

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=zh-tw

Instructions for installing the Google API client library for .NET using NuGet.

```APIDOC
## .NET Client Library

### Description

This guide explains how to start using the Google Slides API with the Google API client library for .NET. Consult the .NET reference documentation and developer guide for details.

### Installing the Library

Install the NuGet package:

```bash
Install-Package Google.Apis
```

### Further Reading

- [Google Slides API .NET Reference Documentation](link_to_dotnet_reference)
- [Google API Client Library for .NET Developer's Guide](link_to_dotnet_guide)
```

--------------------------------

### Google Slides API Guides

Source: https://developers.google.com/workspace/slides/api/guides/performance

Guides for using the Google Slides API, including authentication, creating presentations, and managing slides.

```APIDOC
## Guides

Guides for using the Google Slides API, including authentication, creating presentations, and managing slides.

### Endpoint

N/A (Guides landing page)

### Parameters

N/A

### Request Example

N/A

### Response

N/A
```

--------------------------------

### Sample Setup

Source: https://developers.google.com/workspace/slides/api/quickstart/nodejs_hl=ko

Set up the sample Node.js application by creating an index.js file and adding the provided code.

```APIDOC
## Sample Setup

1. Create a file named `index.js` in your working directory.
2. Paste the following code into the file:

```javascript
import path from 'node:path';
import process from 'node:process';
import {authenticate} from '@google-cloud/local-auth';
import {google} from 'googleapis';

// The scope for reading presentations.
const SCOPES = ['https://www.googleapis.com/auth/presentations.readonly'];
// The path to the credentials file.
const CREDENTIALS_PATH = path.join(process.cwd(), 'credentials.json');

/**
 * Prints the number of slides and elements in a sample presentation.
 * @see https://docs.google.com/presentation/d/1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc/edit
 */
async function listSlides() {
  // Authenticate with Google and get an authorized client.
  const auth = await authenticate({
    scopes: SCOPES,
    keyfilePath: CREDENTIALS_PATH,
  });

  // Create a new Slides API client.
  const slidesApi = google.slides({version: 'v1', auth});
  // Get the presentation data.
  const result = await slidesApi.presentations.get({
    presentationId: '1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc',
  });
  const slides = result.data.slides;
  if (!slides || slides.length === 0) {
    console.log('No slides found.');
    return;
  }
  // Print the number of slides.
  console.log('The presentation contains %s slides:', slides.length);
  // Print the number of elements in each slide.
  (result.data.slides ?? []).forEach((slide, i) => {
    console.log(
      `- Slide #${i + 1} contains ${slide?.pageElements?.length ?? 0}} elements.`, 
    );
  });
}
await listSlides();
```
```

--------------------------------

### Node.js Example: List Slides in a Presentation

Source: https://developers.google.com/workspace/slides/api/quickstart/nodejs_hl=zh-tw

A Node.js script to authenticate with the Google Slides API using provided credentials and fetch information about slides in a specific presentation. It requires a `credentials.json` file for authentication and specifies read-only scope for presentations.

```javascript
import path from 'node:path';
import process from 'node:process';
import {authenticate} from '@google-cloud/local-auth';
import {google} from 'googleapis';

// The scope for reading presentations.
const SCOPES = ['https://www.googleapis.com/auth/presentations.readonly'];
// The path to the credentials file.
const CREDENTIALS_PATH = path.join(process.cwd(), 'credentials.json');

/**
 * Prints the number of slides and elements in a sample presentation.
 * @see https://docs.google.com/presentation/d/1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc/edit
 */
async function listSlides() {
  // Authenticate with Google and get an authorized client.
  const auth = await authenticate({
    scopes: SCOPES,
    keyfilePath: CREDENTIALS_PATH,
  });

  // Create a new Slides API client.
  const slidesApi = google.slides({version: 'v1', auth});
  // Get the presentation data.
  const result = await slidesApi.presentations.get({
    presentationId: '1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc',
  });
  const slides = result.data.slides;
  if (!slides || slides.length === 0) {
    console.log('No slides found.');
    return;
  }
  // Print the number of slides.
  console.log('The presentation contains %s slides:', slides.length);
  // Print the number of elements in each slide.
  (result.data.slides ?? []).forEach((slide, i) => {
    console.log(
      `- Slide #${i + 1} contains ${ // Missing closing brace here
        slide?.pageElements?.length ?? 0
      }} elements.`, // Missing closing brace here
    );
  });
}
await listSlides();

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

### Go Quickstart for Google Slides API

Source: https://developers.google.com/workspace/slides/api/quickstart/go

This snippet demonstrates how to set up and authenticate a Go application to interact with the Google Slides API. It requires the Google API client library for Go and involves obtaining API credentials.

```Go
package main

import (
	"context"
	"encoding/json"
	"fmt"
	"log"
	"net/http"
	"os"
	"os/user"
	"path/filepath"

	"golang.org/x/oauth2"
	"golang.org/x/oauth2/google"
	"google.golang.org/api/option"
	"google.golang.org/api/slides/v1"
)

func getTokenFromWeb(config *oauth2.Config) string {
	authURL := config.AuthCodeURL("state-token", oauth2.AccessTypeOffline)
	fmt.Printf("Go to the following link in your browser then type the authorization code:\n%v\n", authURL)

	var authCode string
	if _, err := fmt.Scan(&authCode); err != nil {
		log.Fatalf("Unable to read authorization code: %v", err)
	}

	tok, err := config.Exchange(context.TODO(), authCode)
	if err != nil {
		log.Fatalf("Unable to retrieve token from web: %v", err)
	}

	return tok.AccessToken
}

func tokenFromFile(file string) (*oauth2.Token, error) {
	f, err := os.Open(file)
	if err != nil {
		return nil, err
	}
	defer f.Close()
	tok := &oauth2.Token{}
	err = json.NewDecoder(f).Decode(tok)
	return tok, err
}

func getClient(ctx context.Context, config *oauth2.Config) *http.Client {
	tokFile := "token.json"
	ttok, err := tokenFromFile(tokFile)
	if err != nil {
		tok := getTokenFromWeb(config)
		ttok.AccessToken = tok
		ttok.RefreshToken = ""
		config.SetBaseTokenURL(config.Endpoint.TokenURL)
		tok.Expiry = config.RenewToken(context.Background(), ttok)
		saveToken(tokFile, ttok)
	}
	return config.Client(ctx, ttok)
}

func saveToken(path string, token *oauth2.Token) {
	fmt.Printf("Token saved: %s\n", path)
	f, err := os.OpenFile(path, os.O_RDWR|os.O_CREATE|os.O_TRUNC, 0600)
	if err != nil {
		log.Fatalf("Unable to cache token %v: %v", path, err)
	}
	defer f.Close()
	json.NewEncoder(f).Encode(token)
}

func main() {
	ctx := context.Background()

	usr, err := user.Current()
	if err != nil {
		log.Fatal(err)
	}
	tokenCacheDir := filepath.Join(usr.HomeDir, ".credentials", "slides.googleapis.com")

	b, err := os.ReadFile(filepath.Join(tokenCacheDir, "credentials.json"))
	if err != nil {
		log.Fatalf("Unable to read client secret file: %v", err)
	}

	config, err := google.ConfigFromJSON(b, slides.SlidesScope)
	if err != nil {
		log.Fatalf("Unable to parse client secret file to config: %v", err)
	}
	client := getClient(ctx, config)

	ssrv, err := slides.NewService(ctx, option.WithHTTPClient(client))
	if err != nil {
		log.Fatalf("Unable to retrieve Slides client: %v", err)
	}

	spreadsheetID := "YOUR_PRESENTATION_ID"
	fmt.Println("Presentations found:")
	resp, err := ssrv.Presentations.Get(spreadsheetID).Do()
	if err != nil {
		log.Fatalf("Unable to retrieve data from API: %v", err)
	}

	fmt.Printf("%s\n", resp.PresentationId)
}

```

--------------------------------

### Install Google Slides API Python Client (setuptools)

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=de

This command installs or upgrades the Google Slides API client library for Python using setuptools. This method can be used if pip is not your primary package manager, and may require sudo privileges.

```bash
easy_install --upgrade google-api-python-client
```

--------------------------------

### Create a New Google Slides Presentation (JavaScript)

Source: https://developers.google.com/workspace/slides/api/quickstart/javascript

This example shows how to create a new Google Slides presentation using the Slides API in JavaScript. It utilizes a previously authenticated client to send a `presentations.create` request. The request body defines the initial presentation title.

```javascript
const {google} = require('googleapis');
const scopes = ['https://www.googleapis.com/auth/presentations'];

async function createPresentation() {
  const auth = await authorize(); // Assumes authorize() from previous example is available
  const slides = google.slides({version: 'v1', auth});

  const presentation = {
    title: 'My New Presentation'
  };

  try {
    const newPresentation = await slides.presentations.create({ resource: presentation });
    console.log('Created presentation ID:', newPresentation.data.presentationId);
    return newPresentation.data.presentationId;
  } catch (err) {
    console.error('The API returned an error:', err);
    return null;
  }
}

// To run this, you would first need to call authorize() and get a valid auth object.
// Example: 
// authorize().then(authClient => {
//   const slides = google.slides({version: 'v1', auth: authClient});
//   slides.presentations.create({ resource: { title: 'My New Presentation' } }).then(response => {
//     console.log('Created presentation ID:', response.data.presentationId);
//   }).catch(console.error);
// }).catch(console.error);

```

--------------------------------

### HTML Structure for Slides API Quickstart

Source: https://developers.google.com/workspace/slides/api/quickstart/javascript

This HTML file sets up the basic structure for the Slides API quickstart. It includes elements for authorization buttons, displaying content, and loading necessary JavaScript libraries. It requires Google API client libraries to be loaded.

```HTML
<!DOCTYPE html>
<html>
  <head>
    <title>Slides API Quickstart</title>
    <meta charset="utf-8" />
  </head>
  <body>
    <p>Slides API Quickstart</p>

    <!--Add buttons to initiate auth sequence and sign out-->
    <button id="authorize_button" onclick="handleAuthClick()">Authorize</button>
    <button id="signout_button" onclick="handleSignoutClick()">Sign Out</button>

    <pre id="content" style="white-space: pre-wrap;"></pre>

    <script type="text/javascript">
      /* exported gapiLoaded */
      /* exported gisLoaded */
      /* exported handleAuthClick */
      /* exported handleSignoutClick */

      // TODO(developer): Set to client ID and API key from the Developer Console
      const CLIENT_ID = '&lt;YOUR_CLIENT_ID&gt;';
      const API_KEY = '&lt;YOUR_API_KEY&gt;';

      // Discovery doc URL for APIs used by the quickstart
      const DISCOVERY_DOC = 'https://slides.googleapis.com/$discovery/rest?version=v1';

      // Authorization scopes required by the API; multiple scopes can be
      // included, separated by spaces.
      const SCOPES = 'https://www.googleapis.com/auth/presentations.readonly';

      let tokenClient;
      let gapiInited = false;
      let gisInited = false;

      document.getElementById('authorize_button').style.visibility = 'hidden';
      document.getElementById('signout_button').style.visibility = 'hidden';

      /**
       * Callback after api.js is loaded.
       */
      function gapiLoaded() {
        gapi.load('client', initializeGapiClient);
      }

      /**
       * Callback after the API client is loaded. Loads the
       * discovery doc to initialize the API.
       */
      async function initializeGapiClient() {
        await gapi.client.init({
          apiKey: API_KEY,
          discoveryDocs: [DISCOVERY_DOC],
        });
        gapiInited = true;
        maybeEnableButtons();
      }

      /**
       * Callback after Google Identity Services are loaded.
       */
      function gisLoaded() {
        tokenClient = google.accounts.oauth2.initTokenClient({
          client_id: CLIENT_ID,
          scope: SCOPES,
          callback: '', // defined later
        });
        gisInited = true;
        maybeEnableButtons();
      }

      /**
       * Enables user interaction after all libraries are loaded.
       */
      function maybeEnableButtons() {
        if (gapiInited &amp;&amp; gisInited) {
          document.getElementById('authorize_button').style.visibility = 'visible';
        }
      }

      /**
       *  Sign in the user upon button click.
       */
      function handleAuthClick() {
        tokenClient.callback = async (resp) => {
          if (resp.error !== undefined) {
            throw (resp);
          }
          document.getElementById('signout_button').style.visibility = 'visible';
          document.getElementById('authorize_button').innerText = 'Refresh';
          await listSlides();
        };

        if (gapi.client.getToken() === null) {
          // Prompt the user to select a Google Account and ask for consent to share their data
          // when establishing a new session.
          tokenClient.requestAccessToken({prompt: 'consent'});
        } else {
          // Skip display of account chooser and consent dialog for an existing session.
          tokenClient.requestAccessToken({prompt: ''});
        }
      }

      /**
       *  Sign out the user upon button click.
       */
      function handleSignoutClick() {
        const token = gapi.client.getToken();
        if (token !== null) {
          google.accounts.oauth2.revoke(token.access_token);
          gapi.client.setToken('');
          document.getElementById('content').innerText = '';
          document.getElementById('authorize_button').innerText = 'Authorize';
          document.getElementById('signout_button').style.visibility = 'hidden';
        }
      }

      /**

```

--------------------------------

### Initialize Gradle Project Structure

Source: https://developers.google.com/workspace/slides/api/quickstart/java

Initializes a new basic Gradle project and creates the standard directory structure for Java source and resources. This is a foundational step for building a Java application with Gradle.

```bash
gradle init --type basic
mkdir -p src/main/java src/main/resources 
```

--------------------------------

### Create an API Key

Source: https://developers.google.com/workspace/slides/api/quickstart/javascript

This section guides you through creating an API key, which is essential for accessing Google APIs. It includes steps to generate the key and recommendations for restricting its usage.

```APIDOC
## Create an API key

An API key is required to access Google APIs. Follow these steps to create one:

### Steps:
1. In the Google Cloud console, navigate to **APIs & Services** > **Credentials**.
2. Click **Create credentials** > **API key**.
3. Your new API key will be displayed. You can copy it for use in your application.

**Recommendations:**
- To prevent unauthorized use, restrict where and for which APIs the API key can be used. Refer to "Add API restrictions" for more details.
```

--------------------------------

### Google Slides API - Get Presentation

Source: https://developers.google.com/workspace/slides/api/quickstart/go_hl=ru

Retrieves a presentation from Google Slides. Requires read-only access to presentations.

```APIDOC
## GET /v1/presentations/{presentationId}

### Description
Retrieves the presentation content.

### Method
GET

### Endpoint
/v1/presentations/{presentationId}

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to retrieve.

### Request Example
```json
{
  "example": "GET /v1/presentations/1a2b3c4d5e6f7g8h9i0j"
}
```

### Response
#### Success Response (200)
- **presentations** (object) - The presentation object, containing slides and presentation properties.

#### Response Example
```json
{
  "example": {
    "presentationId": "1a2b3c4d5e6f7g8h9i0j",
    "slides": [
      {
        "objectId": "someSlideObjectId",
        "pageProperties": {
          "pageType": "SLIDE",
          "width": {
            "magnitude": 1280, "unit": "PIXEL"
          },
          "height": {
            "magnitude": 720, "unit": "PIXEL"
          }
        }
      }
    ]
  }
}
```
```

--------------------------------

### Initialize JSON Factory and Define Token Path (Java)

Source: https://developers.google.com/workspace/slides/api/quickstart/java

Initializes a GsonFactory for JSON processing and defines the directory path for storing authentication tokens. This is a common setup step for Google API clients in Java.

```java
private static final JsonFactory JSON_FACTORY = GsonFactory.getDefaultInstance();
private static final String TOKENS_DIRECTORY_PATH = "tokens";
```

--------------------------------

### Getting Started with UI Transformations

Source: https://developers.google.com/workspace/slides/api/concepts/transforms_hl=tr

This section explains how to simplify transformation and sizing properties by first creating and manipulating page elements using the Slides UI, and then reading their size and transform properties.

```APIDOC
## Getting Started with UI Transformations

### Description
This section guides you on how to leverage the Slides UI to simplify the process of setting element transformations and dimensions.

### Method
GET (Implicit, describes a workflow)

### Endpoint
N/A (Describes UI interaction)

### Steps:
1. Create page elements using the Slides UI.
2. Position and scale these page elements as desired using the Slides UI.
3. Read the `size` and `transform` properties of these elements using the `get` method.
```

--------------------------------

### Google Slides API Overview

Source: https://developers.google.com/workspace/slides/api/concepts/page-elements

This section provides an overview of the Google Slides API, its capabilities, and how to get started with integrating it into your applications.

```APIDOC
## Google Slides API

### Description
The Google Slides API allows you to create, read, and update presentations. You can programmatically manage slides, shapes, text, images, and other elements within a presentation.

### Key Features
*   **Presentation Management**: Create, duplicate, and delete presentations.
*   **Slide Manipulation**: Add, delete, reorder, and duplicate slides.
*   **Element Management**: Insert, update, and delete text, images, shapes, and tables.
*   **Formatting**: Apply formatting to text, shapes, and other elements.

### Getting Started
To use the Google Slides API, you need to:
1.  Enable the Google Slides API in your Google Cloud project.
2.  Set up authentication and authorization using OAuth 2.0.
3.  Use client libraries or make direct HTTP requests to the API endpoints.

### Resources
*   [Google Slides API Overview](https://developers.google.com/slides/api/guides/overview)
*   [API Reference](https://developers.google.com/slides/api/reference/rest)
*   [Quickstarts](https://developers.google.com/slides/api/quickstarts)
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

### Initialize Go Module

Source: https://developers.google.com/workspace/slides/api/quickstart/go_hl=th

Initializes a new Go module in the current directory. This command creates a go.mod file to manage dependencies for your project. It's a fundamental step before adding any external libraries.

```bash
go mod init quickstart
```

--------------------------------

### GET /v1/presentations/{presentationId}

Source: https://developers.google.com/workspace/slides/api/quickstart/javascript

Retrieves a presentation, including all of its slides and page elements.

```APIDOC
## GET /v1/presentations/{presentationId}

### Description
Retrieves a presentation, including all of its slides and page elements.

### Method
GET

### Endpoint
/v1/presentations/{presentationId}

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to retrieve.

### Request Example
```json
{
  "presentationId": "YOUR_PRESENTATION_ID"
}
```

### Response
#### Success Response (200)
- **presentation** (object) - The presentation object, containing slides and page elements.
  - **slides** (array) - An array of slide objects.
    - **pageElements** (array) - An array of page elements within the slide.

#### Response Example
```json
{
  "presentation": {
    "presentationId": "1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc",
    "slides": [
      {
        "objectId": "...',
        "pageElements": [
          {
            "objectId": "...",
            "type": "IMAGE",
            "image": {
              "source": {
                "imageUri": "..."
              }
            }
          }
        ]
      }
    ]
  }
}
```
```

--------------------------------

### HTML Structure for Slides API Quickstart

Source: https://developers.google.com/workspace/slides/api/quickstart/javascript_hl=ru

This HTML code sets up the basic user interface for the Slides API quickstart. It includes buttons for authorization and sign-out, and a preformatted text area to display content. It relies on external JavaScript files for Google API functionality.

```html
<!DOCTYPE html>
<html>
  <head>
    <title>Slides API Quickstart</title>
    <meta charset="utf-8" />
  </head>
  <body>
    <p>Slides API Quickstart</p>

    <!--Add buttons to initiate auth sequence and sign out-->
    <button id="authorize_button" onclick="handleAuthClick()">Authorize</button>
    <button id="signout_button" onclick="handleSignoutClick()">Sign Out</button>

    <pre id="content" style="white-space: pre-wrap;"></pre>

    <script type="text/javascript">
      /* exported gapiLoaded */
      /* exported gisLoaded */
      /* exported handleAuthClick */
      /* exported handleSignoutClick */

      // TODO(developer): Set to client ID and API key from the Developer Console
      const CLIENT_ID = '<YOUR_CLIENT_ID>';
      const API_KEY = '<YOUR_API_KEY>';

      // Discovery doc URL for APIs used by the quickstart
      const DISCOVERY_DOC = 'https://slides.googleapis.com/$discovery/rest?version=v1';

      // Authorization scopes required by the API; multiple scopes can be
      // included, separated by spaces.
      const SCOPES = 'https://www.googleapis.com/auth/presentations.readonly';

      let tokenClient;
      let gapiInited = false;
      let gisInited = false;

      document.getElementById('authorize_button').style.visibility = 'hidden';
      document.getElementById('signout_button').style.visibility = 'hidden';

      /**
       * Callback after api.js is loaded.
       */
      function gapiLoaded() {
        gapi.load('client', initializeGapiClient);
      }

      /**
       * Callback after the API client is loaded. Loads the
       * discovery doc to initialize the API.
       */
      async function initializeGapiClient() {
        await gapi.client.init({
          apiKey: API_KEY,
          discoveryDocs: [DISCOVERY_DOC],
        });
        gapiInited = true;
        maybeEnableButtons();
      }

      /**
       * Callback after Google Identity Services are loaded.
       */
      function gisLoaded() {
        tokenClient = google.accounts.oauth2.initTokenClient({
          client_id: CLIENT_ID,
          scope: SCOPES,
          callback: '', // defined later
        });
        gisInited = true;
        maybeEnableButtons();
      }

      /**
       * Enables user interaction after all libraries are loaded.
       */
      function maybeEnableButtons() {
        if (gapiInited && gisInited) {
          document.getElementById('authorize_button').style.visibility = 'visible';
        }
      }

      /**
       *  Sign in the user upon button click.
       */
      function handleAuthClick() {
        tokenClient.callback = async (resp) => {
          if (resp.error !== undefined) {
            throw (resp);
          }
          document.getElementById('signout_button').style.visibility = 'visible';
          document.getElementById('authorize_button').innerText = 'Refresh';
          await listSlides();
        };

        if (gapi.client.getToken() === null) {
          // Prompt the user to select a Google Account and ask for consent to share their data
          // when establishing a new session.
          tokenClient.requestAccessToken({prompt: 'consent'});
        } else {
          // Skip display of account chooser and consent dialog for an existing session.
          tokenClient.requestAccessToken({prompt: ''});
        }
      }

      /**
       *  Sign out the user upon button click.
       */
      function handleSignoutClick() {
        const token = gapi.client.getToken();
        if (token !== null) {
          google.accounts.oauth2.revoke(token.access_token);
          gapi.client.setToken('');
          document.getElementById('content').innerText = '';
          document.getElementById('authorize_button').innerText = 'Authorize';
          document.getElementById('signout_button').style.visibility = 'hidden';
        }
      }

      /**
       * Prints the number of slides and elements in a sample presentation:
       * https://docs.google.com/presentation/d/1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc/edit
       */
      async function listSlides() {
        let response;
        try {
          response = await gapi.client.slides.presentations.get({

```

--------------------------------

### Install Google Slides API Client Library for .NET via NuGet

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=de

This command installs the Google Slides API client library for .NET using the NuGet package manager. This package provides access to the Google Slides API functionalities within your .NET applications.

```bash
Install-Package Google.Apis.Slides.v1
```

--------------------------------

### Initialize Google Slides API Client (Go)

Source: https://developers.google.com/workspace/slides/api/quickstart/go_hl=ru

This snippet shows how to create a new Google Slides API service client using provided context and HTTP client options. It includes error handling for client creation.

```go
srv, err := slides.NewService(ctx, option.WithHTTPClient(client))
if err != nil {
	log.Fatalf("Unable to retrieve Slides client: %v", err)
}
```

--------------------------------

### Java Code for Google Slides API Quickstart

Source: https://developers.google.com/workspace/slides/api/quickstart/java_hl=es-419

Este snippet de Java implementa el quickstart para la API de Google Slides. Maneja la autenticación OAuth 2.0, la carga de credenciales desde un archivo 'credentials.json' y la obtención de información sobre las diapositivas y elementos de una presentación especificada. Requiere las bibliotecas cliente de Google API para Java.

```java
import com.google.api.client.auth.oauth2.Credential;
import com.google.api.client.extensions.java6.auth.oauth2.AuthorizationCodeInstalledApp;
import com.google.api.client.extensions.jetty.auth.oauth2.LocalServerReceiver;
import com.google.api.client.googleapis.auth.oauth2.GoogleAuthorizationCodeFlow;
import com.google.api.client.googleapis.auth.oauth2.GoogleClientSecrets;
import com.google.api.client.googleapis.javanet.GoogleNetHttpTransport;
import com.google.api.client.http.javanet.NetHttpTransport;
import com.google.api.client.json.JsonFactory;
import com.google.api.client.json.gson.GsonFactory;
import com.google.api.client.util.store.FileDataStoreFactory;
import com.google.api.services.slides.v1.Slides;
import com.google.api.services.slides.v1.SlidesScopes;
import com.google.api.services.slides.v1.model.Page;
import com.google.api.services.slides.v1.model.Presentation;
import java.io.FileNotFoundException;
import java.io.IOException;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.security.GeneralSecurityException;
import java.util.Collections;
import java.util.List;

public class SlidesQuickstart {
  private static final String APPLICATION_NAME = "Google Slides API Java Quickstart";
  private static final JsonFactory JSON_FACTORY = GsonFactory.getDefaultInstance();
  private static final String TOKENS_DIRECTORY_PATH = "tokens";

  /**
   * Global instance of the scopes required by this quickstart.
   * If modifying these scopes, delete your previously saved tokens/ folder.
   */
  private static final List<String> SCOPES = 
      Collections.singletonList(SlidesScopes.PRESENTATIONS_READONLY);
  private static final String CREDENTIALS_FILE_PATH = "/credentials.json";

  /**
   * Creates an authorized Credential object.
   *
   * @param HTTP_TRANSPORT The network HTTP Transport.
   * @return An authorized Credential object.
   * @throws IOException If the credentials.json file cannot be found.
   */
  private static Credential getCredentials(final NetHttpTransport HTTP_TRANSPORT)
      throws IOException {
    // Load client secrets.
    InputStream in = SlidesQuickstart.class.getResourceAsStream(CREDENTIALS_FILE_PATH);
    if (in == null) {
      throw new FileNotFoundException("Resource not found: " + CREDENTIALS_FILE_PATH);
    }
    GoogleClientSecrets clientSecrets = 
        GoogleClientSecrets.load(JSON_FACTORY, new InputStreamReader(in));

    // Build flow and trigger user authorization request.
    GoogleAuthorizationCodeFlow flow = new GoogleAuthorizationCodeFlow.Builder(
        HTTP_TRANSPORT, JSON_FACTORY, clientSecrets, SCOPES)
        .setDataStoreFactory(new FileDataStoreFactory(new java.io.File(TOKENS_DIRECTORY_PATH)))
        .setAccessType("offline")
        .build();
    LocalServerReceiver receiver = new LocalServerReceiver.Builder().setPort(8888).build();
    return new AuthorizationCodeInstalledApp(flow, receiver).authorize("user");
  }

  public static void main(String... args) throws IOException, GeneralSecurityException {
    // Build a new authorized API client service.
    final NetHttpTransport HTTP_TRANSPORT = GoogleNetHttpTransport.newTrustedTransport();
    Slides service = 
        new Slides.Builder(HTTP_TRANSPORT, JSON_FACTORY, getCredentials(HTTP_TRANSPORT))
            .setApplicationName(APPLICATION_NAME)
            .build();

    // Prints the number of slides and elements in a sample presentation:
    // https://docs.google.com/presentation/d/1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc/edit
    String presentationId = "1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc";
    Presentation response = service.presentations().get(presentationId).execute();
    List<Page> slides = response.getSlides();

    System.out.printf("The presentation contains %s slides:\n", slides.size());
    for (int i = 0; i < slides.size(); ++i) {
      System.out.printf("- Slide #%s contains %s elements.\n", i + 1, 
          slides.get(i).getPageElements().size());
    }
  }
}
```

--------------------------------

### Get Presentation

Source: https://developers.google.com/workspace/slides/api/quickstart/python_hl=ru

Retrieves a presentation from Google Slides using its ID.

```APIDOC
## GET /v1/presentations/{presentationId}

### Description
Retrieves the metadata for a presentation, including its slides.

### Method
GET

### Endpoint
/v1/presentations/{presentationId}

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to retrieve.

### Request Example
```json
{
  "presentationId": "YOUR_PRESENTATION_ID"
}
```

### Response
#### Success Response (200)
- **presentationId** (string) - The ID of the presentation.
- **slides** (array) - A list of slides within the presentation.

#### Response Example
```json
{
  "presentationId": "YOUR_PRESENTATION_ID",
  "slides": [
    { "pageId": "slide1_id", "slideProperties": {...} },
    { "pageId": "slide2_id", "slideProperties": {...} }
  ]
}
```
```

--------------------------------

### Install Google Slides API Client Library for Ruby

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=ko

Instructions for installing the Google API client library for Ruby to use with the Google Slides API. This includes details on installing the gem and updating it.

```APIDOC
## Install Google Slides API Client Library for Ruby

If you have not installed the Google API client library for Ruby, install it using `RubyGems`.
You may need to add `sudo` before the command, depending on your system.

```bash
gem install google-api-client
```

If you have already installed the gem, update it to the latest version:

```bash
gem update -y google-api-client
```

Refer to the getting started guide for instructions on making your first request.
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

### Google Slides API Setup

Source: https://developers.google.com/workspace/slides/api/quickstart/java_hl=ru

This section details how to set up your project to use the Google Slides API, including adding necessary dependencies to your build.gradle file.

```APIDOC
## Project Setup

### Dependencies

To use the Google Slides API, add the following dependencies to your `build.gradle` file:

```gradle
repositories {
    mavenCentral()
}

dependencies {
    implementation 'com.google.api-client:google-api-client:2.0.0'
    implementation 'com.google.oauth-client:google-oauth-client-jetty:1.34.1'
    implementation 'com.google.apis:google-api-services-slides:v1-rev20220722-2.0.0'
}
```

### Sample Code

Create a Java file (e.g., `SlidesQuickstart.java`) in `src/main/java/` and include the following code:

```java
import com.google.api.client.auth.oauth2.Credential;
import com.google.api.client.extensions.java6.auth.oauth2.AuthorizationCodeInstalledApp;
import com.google.api.client.extensions.jetty.auth.oauth2.LocalServerReceiver;
import com.google.api.client.googleapis.auth.oauth2.GoogleAuthorizationCodeFlow;
import com.google.api.client.googleapis.auth.oauth2.GoogleClientSecrets;
import com.google.api.client.googleapis.javanet.GoogleNetHttpTransport;
import com.google.api.client.http.javanet.NetHttpTransport;
import com.google.api.client.json.JsonFactory;

// ... (rest of the code)
```
```

--------------------------------

### Java Client Library Installation

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=zh-tw

Instructions for adding the Google API client library for Java to your project using Maven or Gradle.

```APIDOC
## Java Client Library

### Description

This section details how to set up the Google API client library for Java to use the Google Slides API. Refer to the JavaDoc and developer guide for more information.

### Adding to your Project

**Maven**

Add the following to your `pom.xml`:

```xml
<!-- Add Maven dependency here -->
```

Available versions can be found on the Maven Central Repository.

**Gradle**

Add the following to your `build.gradle`:

```groovy
// Add Gradle dependency here
```

Available versions can be found on the Maven Central Repository.

### Further Reading

- [Google Slides API JavaDoc Reference](link_to_javadoc)
- [Google API Client Library for Java Developer's Guide](link_to_java_guide)
```

--------------------------------

### Install Application Libraries

Source: https://developers.google.com/workspace/slides/api/quickstart/nodejs_hl=vi

Instructions for installing the necessary Node.js libraries using npm.

```APIDOC
## Install Application Libraries

### Description
Install the required Google API client libraries for your Node.js application.

### Command
```bash
npm install googleapis@105 @google-cloud/local-auth@2.1.0 --save
```
```

--------------------------------

### Download .NET Client Library

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=es-419

Instructions for installing the Google Slides API client library for .NET using NuGet package manager.

```APIDOC
## Download .NET Client Library

### Description
Install the Google.Apis.Slides.v1 NuGet package to use the Google Slides API client library for .NET.

### Method
Package Manager (NuGet)

### Endpoint
N/A

### Parameters
N/A

### Request Example
```bash
Install-Package Google.Apis.Slides.v1
```

### Response
N/A
```

--------------------------------

### Google Slides API - Client Libraries Overview

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=es

The Google Slides API is an HTTP and JSON-based API that can be interacted with using any standard HTTP client. However, using the official Google API client libraries is recommended for better language integration, enhanced security, and simplified authenticated calls.

```APIDOC
## Introduction to Google Slides API Client Libraries

### Description
The Google Slides API relies on HTTP and JSON, allowing interaction via standard HTTP clients. However, Google API client libraries offer superior language integration, enhanced security, and support for authenticated user calls. These libraries are available in multiple programming languages and abstract away the complexities of manual HTTP request setup and response parsing.

### Supported Languages
- Go
- Java
- JavaScript
- .NET
- Node.js
- Objective-C
- PHP
- Python

### General Usage
To begin, select your programming language and follow the specific installation and usage guides provided for each client library.
```

--------------------------------

### Install google-api-client gem

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=tr

This command installs the 'google-api-client' gem for Ruby using RubyGems. If the gem is already installed, this command will update it to the latest version. You may need to use 'sudo' depending on your system configuration.

```bash
gem install google-api-client
```

```bash
gem update -y google-api-client
```

--------------------------------

### Node.js Client Library Installation

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=zh-tw

Instructions for obtaining the latest Google Slides API client library for Node.js.

```APIDOC
## Node.js Client Library

### Description

Get the latest Google Slides API client library for Node.js to integrate with your applications.

### Obtaining the Library

Refer to the client library's developer guide for installation instructions.

### Further Reading

- [Google Slides API Client Library for Node.js Developer's Guide](link_to_nodejs_guide)
```

--------------------------------

### Install Client Library

Source: https://developers.google.com/workspace/slides/api/quickstart/nodejs_hl=he

Install the necessary Google client libraries using npm.

```APIDOC
## Install Client Library

### Description
Install the Google client libraries using npm.

### Method
Command Line

### Command
```bash
npm install googleapis@105 @google-cloud/local-auth@2.1.0 --save
```
```

--------------------------------

### Get Authorized Credentials (Java)

Source: https://developers.google.com/workspace/slides/api/quickstart/java

Creates an authorized Credential object required for making authenticated calls to the Slides API. This method takes an HTTP transport object and throws an IOException if the credentials file is not found.

```java
private static Credential getCredentials(final NetHttpTransport HTTP_TRANSPORT)
      throws IOException {
    // Load client secrets.
```

--------------------------------

### Fetch Google Slides API and OAuth2 Client Libraries for Go

Source: https://developers.google.com/workspace/slides/api/quickstart/go_hl=th

Downloads the Google Slides API client library (v1) and the Google OAuth2.0 package. These libraries are essential for making authenticated requests to the Google Slides API from your Go application.

```bash
go get google.golang.org/api/slides/v1
go get golang.org/x/oauth2/google
```

--------------------------------

### Initialize and Get Presentation - JavaScript

Source: https://developers.google.com/workspace/slides/api/quickstart/nodejs

Initializes the Google Slides API client and retrieves presentation data using a given presentation ID. This requires the google-api-javascript-client library and authentication. It outputs the presentation's slides or logs if no slides are found.

```javascript
const slidesApi = google.slides({
    version: 'v1',
    auth: auth
});

// Get the presentation data.
const result = await slidesApi.presentations.get({
    presentationId: '1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc',
});
const slides = result.data.slides;

if (!slides || slides.length === 0) {
    console.log('No slides found.');
    return;
}

// Print the number of slides.
console.log('The presentation contains %s slides:', slides.length);
// Print the number of elements in each slide.
```

--------------------------------

### Create a New Presentation - Google Slides API JavaScript

Source: https://developers.google.com/workspace/slides/api/quickstart/javascript

This example demonstrates how to create a new Google Slides presentation using the Slides API. It sends a POST request to the presentations.create endpoint with a JSON body specifying the presentation title. The response contains the newly created presentation's ID and properties.

```javascript
function createPresentation() {
  return gapi.client.slides.presentations.create({
    'title': 'New Presentation Title'
  });
}
```

--------------------------------

### Slides API Quickstart HTML and JavaScript

Source: https://developers.google.com/workspace/slides/api/quickstart/javascript_hl=ru

This code snippet demonstrates how to set up and authenticate with the Google Slides API using HTML and JavaScript. It includes functions for authorization, sign-out, and initiating API calls.

```APIDOC
## Slides API Quickstart

### Description
This is an HTML file with embedded JavaScript to quickly get started with the Google Slides API. It handles user authentication and provides buttons to authorize, sign out, and initiate API interactions.

### Method
N/A (Client-side HTML/JavaScript)

### Endpoint
N/A (Client-side execution)

### Parameters
#### Path Parameters
N/A

#### Query Parameters
N/A

#### Request Body
N/A

### Request Example
N/A (Example is in the HTML structure)

### Response
#### Success Response (200)
N/A (Responses are handled within JavaScript functions)

#### Response Example
N/A
```

--------------------------------

### Go: Authenticate and Get Slides API Client

Source: https://developers.google.com/workspace/slides/api/quickstart/go_hl=ru

This Go code snippet demonstrates how to authenticate with Google OAuth2 and obtain an HTTP client configured for the Google Slides API. It handles token retrieval from a file or initiates the authorization flow if the token is missing. This client is then used to interact with the Slides API.

```Go
package main

import (
	"context"
	"encoding/json"
	"fmt"
	"log"
	"net/http"
	"os"

	"golang.org/x/oauth2"
	"golang.org/x/oauth2/google"
	"google.golang.org/api/option"
	"google.golang.org/api/slides/v1"
)

// Retrieve a token, saves the token, then returns the generated client.
func getClient(config *oauth2.Config) *http.Client {
	// The file token.json stores the user's access and refresh tokens, and is
	// created automatically when the authorization flow completes for the first
	// time.
	tokFile := "token.json"
	ttok, err := tokenFromFile(tokFile)
	if err != nil {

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

### HTTP Requests for Google Slides API

Source: https://developers.google.com/workspace/slides/api/samples_hl=pl

These examples demonstrate common actions in Google Slides as HTTP requests, making them language-independent. For language-specific implementations, refer to guides on using Google API client libraries.

```HTTP
POST https://slides.googleapis.com/v1/presentations
{
  "title": "My New Presentation"
}
```

```HTTP
POST https://slides.googleapis.com/v1/presentations/{presentationId}:batchUpdate
{
  "requests": [
    {
      "createSlide": {
        "slideLayoutReference": {
          "predefinedLayout": "TITLE_AND_BODY"
        }
      }
    }
  ]
}
```

```HTTP
POST https://slides.googleapis.com/v1/presentations/{presentationId}:batchUpdate
{
  "requests": [
    {
      "insertText": {
        "text": "Hello, World!",
        "insertionPoint": {
          "pageObjectId": "page_id",
          "objectId": "shape_id"
        }
      }
    }
  ]
}
```

--------------------------------

### Google Slides API Overview

Source: https://developers.google.com/workspace/slides/api/guides/add-chart

This section provides a general overview of the Google Slides API, its capabilities, and how to get started.

```APIDOC
## Google Slides API

### Description
The Google Slides API allows you to programmatically create, read, and update presentations.

### Key Features
*   Create new presentations.
*   Add, delete, and reorder slides.
*   Insert and format text.
*   Add images and shapes.
*   Work with themes and layouts.

### Getting Started
To use the Slides API, you need to set up a Google Cloud project, enable the Slides API, and create credentials.
```

--------------------------------

### HTTP Request Examples for Google Slides API Recipes

Source: https://developers.google.com/workspace/slides/api/samples_hl=pt-br

These examples demonstrate common actions in Slides as HTTP requests, making them language-neutral. They are categorized into basic read/write operations, element operations, presentation operations, slide operations, table operations, and transform operations. Use `presentations.batchUpdate` for efficiency.

```HTTP
POST https://slides.googleapis.com/v1/presentations/PRESENTATION_ID:batchUpdate \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Accept: application/json" \
-H "Content-Type: application/json" \
--compressed \
{
  "requests": [
    {
      "createSlide": {
        "insertionPoint": 0
      }
    }
  ]
}
```

```HTTP
POST https://slides.googleapis.com/v1/presentations/PRESENTATION_ID:batchUpdate \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Accept: application/json" \
-H "Content-Type: application/json" \
--compressed \
{
  "requests": [
    {
      "insertText": {
        "text": "My new text.",
        "insertionPoint": {
          "objectId": "OBJECT_ID"
        }
      }
    }
  ]
}
```

```HTTP
POST https://slides.googleapis.com/v1/presentations/PRESENTATION_ID:batchUpdate \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Accept: application/json" \
-H "Content-Type: application/json" \
--compressed \
{
  "requests": [
    {
      "addShape": {
        "shapeType": "TEXT_BOX",
        "objectId": "newObjectId",
        "transform": {
          "scaleX": 1,
          "scaleY": 1,
          "translateX": 100,
          "translateY": 100,
          "unit": "EM'
        }
      }
    }
  ]
}
```

--------------------------------

### Install Client Library

Source: https://developers.google.com/workspace/slides/api/quickstart/nodejs_hl=ko

Install the necessary Google API client libraries using npm.

```APIDOC
## Install Client Library

Use npm to install the libraries:

```bash
npm install googleapis@105 @google-cloud/local-auth@2.1.0 --save
```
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

### Ruby Client Library Installation

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=bn

Instructions for installing the `google-api-client` gem for Ruby to use with the Google Slides API.

```APIDOC
## Ruby Client Library Installation

### Description
This page contains information on getting started with the Google Slides API using the Google API Client Library for Ruby. It details how to install the necessary gem, `google-api-client`, using RubyGems.

### Install `google-api-client` Gem
Depending on your system, you may need to prepend `sudo` to these commands.

If you haven't installed the Google API Client Library for Ruby before, install it using `RubyGems`:

```bash
gem install google-api-client
```

If you already have the gem installed, update it to the latest version:

```bash
gem update -y google-api-client
```

### Further Information
* [Read the getting started guide for the Google API Client Library for Ruby.](link-to-ruby-guide)
```

--------------------------------

### Create Slides API Client in Go

Source: https://developers.google.com/workspace/slides/api/quickstart/go

This snippet demonstrates how to create a new Google Slides API service client using provided context and HTTP client options. It includes error handling for client creation. This requires the 'golang.org/x/oauth2' and 'google.golang.org/api/slides/v1' packages.

```go
import (
	"context"
	"log"

	"golang.org/x/oauth2"
	"google.golang.org/api/slides/v1"
)

func createSlidesClient(ctx context.Context, client *oauth2.Client) *slides.Service {
	srv, err := slides.NewService(ctx, option.WithHTTPClient(client))
	if err != nil {
		log.Fatalf("Unable to retrieve Slides client: %v", err)
	}
	return srv
}
```

--------------------------------

### Add Google Slides API Client Library to Maven Project

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=es

This snippet shows how to add the Google Slides API client library as a dependency in a Maven project's `pom.xml` file. It assumes you are using Maven for project management. Consult the Maven Central repository for available versions.

```xml
<dependency>
    <groupId>com.google.apis</groupId>
    <artifactId>google-api-services-slides</artifactId>
    <version>v1-rev20220702</version>
</dependency>
```

--------------------------------

### Maven Dependency for Google Slides API (Java)

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=zh-cn

This snippet shows the Maven dependency required to add the Google Slides API client library to a Java project. Ensure you check the Maven Central Repository for the latest available versions.

```xml
<dependency>
    <groupId>com.google.apis</groupId>
    <artifactId>google-api-services-slides</artifactId>
    <version>v1-rev20220701</version>
</dependency>
```

--------------------------------

### JavaScript Quickstart Code for Google Slides API

Source: https://developers.google.com/workspace/slides/api/quickstart/nodejs

This JavaScript code snippet initializes the Google Slides API client using credentials from a local file. It requires the 'googleapis' and '@google-cloud/local-auth' libraries and assumes a 'credentials.json' file is present in the working directory.

```javascript
import path from 'node:path';

```

--------------------------------

### Authenticate and Get Google Slides API Client in Go

Source: https://developers.google.com/workspace/slides/api/quickstart/go_hl=ru

This Go function, `getClient`, handles authentication for the Google Slides API. It attempts to load existing tokens from 'token.json'. If the token is not found or invalid, it initiates a web-based OAuth2 flow to obtain new tokens and saves them. Finally, it returns an authenticated `*http.Client` to interact with the Slides API. Dependencies include oauth2, google, and slides API client libraries.

```go
import (
	"context"
	"golang.org/x/oauth2"
	"golang.org/x/oauth2/google"
	"google.golang.org/api/option"
	"google.golang.org/api/slides/v1"
	"net/http"
)

// Retrieve a token, saves the token, then returns the generated client.
func getClient(config *oauth2.Config) *http.Client {
	// The file token.json stores the user's access and refresh tokens, and is
	// created automatically when the authorization flow completes for the first
	// time.
	tokFile := "token.json"
	ttok, err := tokenFromFile(tokFile)
	if err != nil {
		tok = getTokenFromWeb(config)
		saveToken(tokFile, tok)
	}
	return config.Client(context.Background(), tok)
}

// Placeholder for tokenFromFile function
func tokenFromFile(file string) (*oauth2.Token, error) {
	// Implementation to read token from file
	return nil, fmt.Errorf("token not found")
}

// Placeholder for getTokenFromWeb function
func getTokenFromWeb(config *oauth2.Config) *oauth2.Token {
	// Implementation for web-based token retrieval
	return nil
}

// Placeholder for saveToken function
func saveToken(path string, token *oauth2.Token) {
	// Implementation to save token to file
}
```

--------------------------------

### Slides API: Create a Slide

Source: https://developers.google.com/workspace/slides/api/samples

Demonstrates the process of creating a new slide within a Google Slides presentation using the Slides API. This recipe provides language-neutral HTTP request examples and links to language-specific implementation guides.

```HTTP
POST https://slides.googleapis.com/v1/presentations/{presentationId}:batchUpdate
{
  "requests": [
    {
      "createSlide": {
        "slideLayoutReference": {
          "predefinedLayout": "TITLE_AND_BODY"
        }
      }
    }
  ]
}
```

--------------------------------

### Add Google Slides API Client Library to Gradle Project

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=es

This snippet demonstrates how to include the Google Slides API client library in a Gradle project's `build.gradle` file. It is designed for projects managed with Gradle. Check the Maven Central repository for the latest version information.

```gradle
compile 'com.google.apis:google-api-services-slides:v1-rev20220702'
```

--------------------------------

### Google Slides API Examples Overview

Source: https://developers.google.com/workspace/slides/api/samples_hl=tr

This section provides a series of example applications and "recipes" that demonstrate how to translate an intended Google Slides operation into a Google Slides API request.

```APIDOC
## Overview

This section provides a series of example applications and "recipes" that demonstrate how to translate an intended Google Slides operation into a Google Slides API request.

These examples are presented as HTTP requests to be language-independent. To learn how to implement Google Slides API request protocols in a specific language, refer to the guides below:

*   Creating presentations
*   Adding shapes and text
*   Merging data into a presentation
*   Adding charts to a slide
*   Editing and formatting text

### Categories of Recipes:

*   **Basic Reading**: Recipes demonstrating common ways to read information from a presentation.
*   **Basic Writing**: Recipes demonstrating common ways to write a presentation.
*   **Element Operations**: Recipes demonstrating common slide element creation and editing tasks.
*   **Presentation Operations**: Recipes demonstrating how to create a presentation and make changes to it.
*   **Slide Operations**: Recipes demonstrating how to create, move, and delete slides in a presentation.
*   **Table Operations**: Recipes demonstrating how to create and edit tables within a slide.
*   **Transformation Operations**: Recipes demonstrating how to resize and reposition elements on a slide.

### Best Practices:

*   **Batch Updates**: Use the `presentations.batchUpdate` method to combine multiple update requests into a single method call. This reduces client HTTP overhead, minimizes the number of queries, minimizes the number of revisions in the presentation, and applies all changes atomically.
*   **Field Masks**: Use field masks when reading and updating presentations, pages, and page elements to further improve performance.
```

--------------------------------

### Google Slides API - Create Presentation

Source: https://developers.google.com/workspace/slides/api/quickstart/go_hl=ru

Creates a new, blank presentation in Google Slides. Requires write access to presentations.

```APIDOC
## POST /v1/presentations

### Description
Creates a new presentation.

### Method
POST

### Endpoint
/v1/presentations

### Parameters
#### Request Body
- **title** (string) - Required - The title of the new presentation.

### Request Example
```json
{
  "example": {
    "title": "My New Presentation"
  }
}
```

### Response
#### Success Response (200)
- **presentationId** (string) - The ID of the newly created presentation.

#### Response Example
```json
{
  "example": {
    "presentationId": "newPresentationId12345"
  }
}
```
```

--------------------------------

### GET /v1/spreadsheets/{spreadsheetId}/values/{range}

Source: https://developers.google.com/workspace/slides/api/guides/merge

Retrieves values from a specified range in a Google Sheet. This example shows how to fetch customer data and process it.

```APIDOC
## GET /v1/spreadsheets/{spreadsheetId}/values/{range}

### Description
Retrieves values from a specified range in a Google Sheet. This example demonstrates fetching customer data from a sheet and iterating through the rows to extract customer names.

### Method
GET

### Endpoint
/v1/spreadsheets/{spreadsheetId}/values/{range}

### Parameters
#### Path Parameters
- **spreadsheetId** (string) - Required - The ID of the spreadsheet.
- **range** (string) - Required - The A1 notation of the range to retrieve values from (e.g., 'Customers!A2:M6').

#### Query Parameters
None

#### Request Body
None

### Request Example
```javascript
const dataRangeNotation = 'Customers!A2:M6';
try {
  gapi.client.sheets.spreadsheets.values.get({
    spreadsheetId: dataSpreadsheetId,
    range: dataRangeNotation,
  }).then((sheetsResponse) => {
    const values = sheetsResponse.result.values;
    // Process the retrieved values
    for (let i = 0; i < values.length; i++) {
      const row = values[i];
      const customerName = row[2]; // name in column 3
      // Further processing...
    }
  });
} catch (err) {
  console.error('Error retrieving sheet data:', err);
}
```

### Response
#### Success Response (200)
- **values** (array) - A list of lists representing the rows and columns of data within the specified range.

#### Response Example
```json
{
  "values": [
    [ "Customer Name 1", "Email 1", ... ],
    [ "Customer Name 2", "Email 2", ... ],
    ...
  ]
}
```
```

--------------------------------

### PHP Google Slides API Setup and Image Creation (PHP)

Source: https://developers.google.com/workspace/slides/api/guides/add-image_hl=ru

This PHP snippet shows the basic setup for using the Google Slides API, including importing necessary classes from the Google client library. It prepares for image creation operations within a Google Slides presentation. Further implementation details for the actual image creation process would follow this setup.

```php
<?php
use Google\Client;
use Google\Service\Drive;
use Google\Service\Slides;

```

--------------------------------

### Gradle Dependency for Google Slides API (Java)

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=zh-cn

This snippet shows the Gradle dependency required to add the Google Slides API client library to a Java project. Ensure you check the Maven Central Repository for the latest available versions.

```gradle
implementation 'com.google.apis:google-api-services-slides:v1-rev20220701'
```

--------------------------------

### Authenticate and Get Google Slides API Client (Go)

Source: https://developers.google.com/workspace/slides/api/quickstart/go

This Go code snippet demonstrates how to authenticate with Google OAuth 2.0 and obtain an HTTP client configured for the Google Slides API. It handles token retrieval from a file ('token.json') and falls back to a web-based authorization flow if the token is not found. The generated client can then be used to make API calls.

```Go
package main

import (
	"context"
	"encoding/json"
	"fmt"
	"log"
	"net/http"
	"os"

	"golang.org/x/oauth2"
	"golang.org/x/oauth2/google"
	"google.golang.org/api/option"
	"google.golang.org/api/slides/v1"
)

// Retrieve a token, saves the token, then returns the generated client.
func getClient(config *oauth2.Config) *http.Client {
	// The file token.json stores the user's access and refresh tokens, and is
	// created automatically when the authorization flow completes for the first
	// time.
	tokFile := "token.json"
	ttok, err := tokenFromFile(tokFile)
	if err != nil {
		tok = getTokenFromWeb(config)
		saveToken(tokFile, tok)
	}
	return config.Client(context.Background(), tok)
}


```

--------------------------------

### Configure build.gradle for Java Application

Source: https://developers.google.com/workspace/slides/api/quickstart/java

Defines the project as a Java application and specifies the main class to be executed. This build script is essential for compiling and running the Java application using Gradle.

```Groovy
apply plugin: 'java'
apply plugin: 'application'

mainClassName = 'SlidesQuickstart'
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

### Google Slides API - Recipes

Source: https://developers.google.com/workspace/slides/api/samples_hl=pl

Find code examples ('recipes') that illustrate how to perform common actions in Google Slides using the API, presented as independent HTTP requests.

```APIDOC
## Google Slides API Recipes

### Description
Recipes demonstrate how to express common actions in Google Slides as API requests. These examples are presented as standalone HTTP requests for language independence. Guidance on implementing these requests in specific languages using Google API client libraries is available in the linked guides.

### Method
HTTP POST

### Endpoint
`https://slides.googleapis.com/v1/presentations/{presentationId}:batchUpdate`

### Parameters
#### Path Parameters
- `presentationId` (string) - Required - The ID of the presentation to update.

#### Request Body
- `requests` (array of objects) - Required - A list of update requests to perform.

### Request Example
(Example depends on the specific recipe, e.g., creating a slide, adding text, merging data, etc.)

### Response
#### Success Response (200)
```json
{
  "presentationId": "string",
  "replies": [
    {
      "createSlide": {
        "objectId": "string"
      }
    }
  ]
}
```

### Notes
- Use the `presentations.batchUpdate` method to combine multiple update requests into a single method call for efficiency.
- Utilize field masks when reading and updating presentations, slides, and page elements to improve performance.

### Recipe Categories:
- **Basic Reads**: Demonstrating common ways to read information from a presentation.
- **Basic Writes**: Demonstrating common ways to write to a presentation.
- **Element Operations**: Common tasks related to creating and editing page elements.
- **Presentation Operations**: Creating and managing presentations.
- **Slide Operations**: Creating, moving, and deleting slides.
- **Table Operations**: Creating and editing tables on a slide.
- **Transformations**: Resizing and repositioning elements on a slide.
```

--------------------------------

### Initialize Google Slides API Client - JavaScript

Source: https://developers.google.com/workspace/slides/api/quickstart/javascript

This snippet shows how to initialize the Google API client library and load the Slides API. It requires the `google-api-javascript-client` library and sets up the discovery document for the Slides API.

```javascript
function initializeClient() {
  return gapi.client.init({
    'apiKey': 'YOUR_API_KEY',
    'clientId': 'YOUR_CLIENT_ID.apps.googleusercontent.com',
    'scope': 'https://www.googleapis.com/auth/presentations'
  });
}
```

--------------------------------

### Go Client Library

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=es-419

Instructions for obtaining and using the Google Slides API client library for Go, including a link to the developer's guide.

```APIDOC
## Go Client Library

### Description
Obtain the latest Google Slides API client library for Go and refer to the client library developer's guide for integration.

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

### Install Google API Client Gem for Ruby

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=id

This command installs the `google-api-client` gem for Ruby using RubyGems. You may need to use `sudo` depending on your system's configuration. This is the primary step for integrating Google APIs with Ruby applications.

```bash
gem install google-api-client
```

--------------------------------

### Get Presentation Data and Count Slides in Go

Source: https://developers.google.com/workspace/slides/api/quickstart/go_hl=ru

Retrieves a Google Slides presentation by its ID and then prints the total number of slides. It utilizes the Slides API client ('srv') and requires the 'fmt' and 'log' packages. The presentation ID is a string input, and the output is printed to the console. Error handling is included.

```go
presentationId := "1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc"
presentation, err := srv.Presentations.Get(presentationId).Do()
if err != nil {
	log.Fatalf("Unable to retrieve data from presentation: %v", err)
}

fmt.Printf("The presentation contains %d slides:\n", len(presentation.Slides))
```

--------------------------------

### Google Slides API Guides

Source: https://developers.google.com/workspace/slides/api/guides/batch

This section contains guides for using the Google Slides API. Developers can find information on various aspects of the API to help them integrate Google Slides functionality into their applications.

```APIDOC
## Google Slides API Guides

### Description
This section contains guides for using the Google Slides API. Developers can find information on various aspects of the API to help them integrate Google Slides functionality into their applications.

### Endpoint
N/A (Documentation Index)

### Parameters
N/A

### Request Example
N/A

### Response
N/A
```

--------------------------------

### Working with Page Element Transformations in Google Slides

Source: https://developers.google.com/workspace/slides/api/concepts/transforms_hl=fa

This section provides an overview of how to work with transformations and element sizes in the Google Slides API. It suggests a workflow for beginners to get started by using the UI and then reading the transformations.

```APIDOC
## Getting Started with Page Element Transformations

### Description
This guide explains the fundamental concepts used in transforming page elements (moving, rotating, scaling, and cropping), with a particular focus on the underlying affine transformation and its operations. For more detailed guidance on using affine transformations to achieve specific results, refer to the guide on Shape Sizing and Positioning.

The visual size and position of a page element are controlled by two properties: _size_ and _transform_. Size describes the ideal or intrinsic size of the page element being created. The transform specifies a 2D affine transformation matrix that determines how an object is transformed from its intrinsic size to achieve its final visual appearance.

When you select a page element in the Slides UI and resize it using the adjustment handles, you are actually updating this transformation matrix. Moving the element across the page or rotating it also updates the element's transformation matrix.

### Suggested Workflow
Matrix calculations used for transforming and resizing page elements are powerful but can be daunting at first. Most of this page describes these calculations. However, you can simplify the specification of transforms and sizes using the following method:

1. Create page elements using the Slides UI.
2. Modify these page elements using the Slides UI to your desired state.
3. Read the size and transform of those elements using the `get` method.

This can be sufficient for getting started. The rest of this guide explains the transformation calculations you can use to manipulate page elements in detail.
```

--------------------------------

### GET /v1/presentations/{presentationId}/pages/{pageId}

Source: https://developers.google.com/workspace/slides/api/samples/reading_hl=it

Retrieves a list of object IDs for all page elements on a specific page within a presentation.

```APIDOC
## GET /v1/presentations/{presentationId}/pages/{pageId}

### Description
Retrieves a list of object IDs for all page elements on a specific page within a presentation.

### Method
GET

### Endpoint
`https://slides.googleapis.com/v1/presentations/PRESENTATION_ID/pages/PAGE_ID?fields=pageElements.objectId`

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation.
- **pageId** (string) - Required - The ID of the page.

#### Query Parameters
- **fields** (string) - Optional - Specifies the fields to return, e.g., `pageElements.objectId`.

### Request Example
```http
GET https://slides.googleapis.com/v1/presentations/1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc/pages/ge63a4b4_1_0?fields=pageElements.objectId
```

### Response
#### Success Response (200)
- **pageElements** (array) - A list of page element objects, each containing an `objectId`.
  - **objectId** (string) - The unique identifier for the page element.

#### Response Example
```json
{
  "pageElements": [
    {
      "objectId": "ge63a4b4_1_5"
    },
    {
      "objectId": "ge63a4b4_1_6"
    },
    {
      "objectId": "ge63a4b4_1_7"
    },
    {
      "objectId": "ge63a4b4_1_8"
    }
  ]
}
```
```

--------------------------------

### Initialize Google Slides API Service Client in Go

Source: https://developers.google.com/workspace/slides/api/quickstart/go_hl=ru

This Go code snippet demonstrates how to create a new Google Slides API service client. It utilizes an authenticated HTTP client (obtained from a previous step) to establish the connection. Error handling is included for the service initialization process.

```go
srv, err := slides.NewService(ctx, option.WithHTTPClient(client))
if err != nil {
	// Handle error
}
```

--------------------------------

### Get Thumbnail - Google Slides API

Source: https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations.pages/getThumbnail

This example demonstrates how to use the Google Slides API to get a thumbnail of a presentation page. It requires the presentation ID and page ID. Optional parameters include thumbnail size and JPEG quality. The response will be the thumbnail image data.

```javascript
// JavaScript example using the Google API Client Library
// Assumes you have authenticated and loaded the Slides API

gapi.client.slides.presentations.pages.getThumbnail({
  presentationId: 'YOUR_PRESENTATION_ID',
  pageId: 'YOUR_PAGE_ID',
  thumbnailSize: 'LARGE' // Optional: SMALL, MEDIUM, LARGE, THUMBNAIL_SIZE_UNSPECIFIED
}).then(function(response) {
  // Handle the thumbnail image data
  console.log('Thumbnail received:', response.body);
}, function(err) {
  console.error('Error fetching thumbnail:', err);
});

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

### Get OAuth2 Token from Web - Go

Source: https://developers.google.com/workspace/slides/api/quickstart/go_hl=ru

This Go function retrieves an OAuth2 token from a web-based authorization flow. It requires an oauth2.Config object, which should be pre-configured with client credentials. The function prints an authorization URL to the console, prompts the user to enter the authorization code, and then exchanges the code for an access token and refresh token. Error handling is included for reading the authorization code and for the token exchange process.

```go
func getTokenFromWeb(config *oauth2.Config) *oauth2.Token {
	authURL := config.AuthCodeURL("state-token", oauth2.AccessTypeOffline)
	fmt.Printf("Go to the following link in your browser then type the "+
		"authorization code: \n%v\n", authURL)

	var authCode string
	if _, err := fmt.Scan(&authCode); err != nil {
		log.Fatalf("Unable to read authorization code: %v", err)
	}

	tok, err := config.Exchange(context.TODO(), authCode)
	if err != nil {
		// The original snippet was cut off here, but typically you would handle the error, e.g.:
		// log.Fatalf("Unable to retrieve token from web: %v", err)
	}

	return tok
}
```

--------------------------------

### Batch Update Presentation

Source: https://developers.google.com/workspace/slides/api/guides/add-image

The batchUpdate method allows you to apply a list of update requests to a presentation. This example demonstrates how to create an image within a slide, specifying its position and unit.

```APIDOC
## POST /v1/presentations/{presentationId}:batchUpdate

### Description
Applies a list of update requests to a presentation. This example shows how to create an image with specific positioning.

### Method
POST

### Endpoint
`/v1/presentations/{presentationId}:batchUpdate`

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to update.

#### Request Body
- **requests** (array) - Required - A list of requests to be executed.
  - **createImage** (object) - Request to create an image.
    - **objectId** (string) - Optional - The object ID for the image.
    - **url** (string) - Required - The URL of the image to create.
    - **transform** (object) - Optional - The transformation to apply to the image.
      - **scaleX** (number) - Optional - The X scale factor.
      - **scaleY** (number) - Optional - The Y scale factor.
      - **translateX** (number) - Optional - The X translation.
      - **translateY** (number) - Optional - The Y translation.
      - **unit** (string) - Optional - The unit for transformations (e.g., 'EMU').

### Request Example
```json
{
  "requests": [
    {
      "createImage": {
        "url": "https://www.example.com/image.jpg",
        "transform": {
          "scaleX": 1.0,
          "scaleY": 1.0,
          "translateX": 0,
          "translateY": 100000,
          "unit": "EMU"
        }
      }
    }
  ]
}
```

### Response
#### Success Response (200)
- **replies** (array) - A list of replies corresponding to the requests.
  - **createImage** (object) - Contains information about the created image.
    - **objectId** (string) - The ID of the created image.

#### Response Example
```json
{
  "replies": [
    {
      "createImage": {
        "objectId": "a1b2c3d4-e5f6-7890-1234-567890abcdef"
      }
    }
  ]
}
```
```

--------------------------------

### Change to the working directory with Go

Source: https://developers.google.com/workspace/slides/api/quickstart/go

This command changes the current directory to the newly created project directory. This ensures subsequent commands operate within the project's scope.

```bash
cd quickstart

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

### Install Google Slides API Python Client (pip)

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=de

This command installs or upgrades the Google Slides API client library for Python using pip, the preferred package manager. This ensures you have the latest version for your Python projects.

```bash
pip install --upgrade google-api-python-client
```

--------------------------------

### GET /v1/presentations/{presentationId}?fields=slides.objectId

Source: https://developers.google.com/workspace/slides/api/samples/reading_hl=es

Retrieves a list of all slide object IDs from a presentation. These IDs can be used to reference specific slides in subsequent API requests.

```APIDOC
## GET /v1/presentations/{presentationId}?fields=slides.objectId

### Description
Retrieves a list of all slide object IDs from a presentation. These IDs are returned in slide order and can be used to indicate specific slides in subsequent API requests. You can get object IDs for master and layout pages similarly using `fields=masters.objectId` and `fields=layout.objectId`.

### Method
GET

### Endpoint
`https://slides.googleapis.com/v1/presentations/PRESENTATION_ID?fields=slides.objectId`

### Parameters
#### Path Parameters
- **PRESENTATION_ID** (string) - Required - The ID of the presentation. This can be found in the presentation's URL.

#### Query Parameters
- **fields** (string) - Optional - Specifies the fields to return, in this case `slides.objectId`.

### Request Example
```http
GET https://slides.googleapis.com/v1/presentations/1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc?fields=slides.objectId
```

### Response
#### Success Response (200)
- **slides** (array) - A list of slide objects, each containing an `objectId`.
  - **objectId** (string) - The unique identifier for the slide.

#### Response Example
```json
{
  "slides": [
    {
      "objectId": "ge63a4b4_1_0"
    },
    {
      "objectId": "ge63a4b4_1_9"
    },
    {
      "objectId": "ge63a4b4_1_23"
    },
    {
      "objectId": "ge63a4b4_1_35"
    },
    {
      "objectId": "ge63a4b4_1_43"
    }
  ]
}
```
```

--------------------------------

### GET /v1/presentations/{presentationId}/pages/{pageId}?fields=pageElements.objectId

Source: https://developers.google.com/workspace/slides/api/samples/reading_hl=fr

Retrieves a list of object IDs for all elements on a specific page within a presentation.

```APIDOC
## GET /v1/presentations/{presentationId}/pages/{pageId}?fields=pageElements.objectId

### Description
Retrieves a list of object IDs for all elements present on a specified page within a Google Slides presentation. This is useful for targeting specific elements for further operations.

### Method
GET

### Endpoint
`https://slides.googleapis.com/v1/presentations/PRESENTATION_ID/pages/PAGE_ID?fields=pageElements.objectId`

### Parameters
#### Path Parameters
- **PRESENTATION_ID** (string) - Required - The ID of the presentation.
- **PAGE_ID** (string) - Required - The ID of the page within the presentation.

#### Query Parameters
- **fields** (string) - Required - Specifies the fields to return, in this case `pageElements.objectId`.

### Request Example
```
GET https://slides.googleapis.com/v1/presentations/1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc/pages/ge63a4b4_1_0?fields=pageElements.objectId
```

### Response
#### Success Response (200)
- **pageElements** (array) - A list of page element objects, each containing an `objectId`.
  - **objectId** (string) - The unique ID of the page element.

#### Response Example
```json
{
  "pageElements": [
    {
      "objectId": "ge63a4b4_1_5"
    },
    {
      "objectId": "ge63a4b4_1_6"
    },
    {
      "objectId": "ge63a4b4_1_7"
    },
    {
      "objectId": "ge63a4b4_1_8"
    }
  ]
}
```
```

--------------------------------

### Install Google Slides API Client Library for Java (Maven)

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=zh-tw

Add the Google API client library for Java to your project's pom.xml file to interact with the Google Slides API. This enables language integration, enhanced security, and support for authorized calls.

```xml
<dependency>
    <groupId>com.google.apis</groupId>
    <artifactId>google-api-services-slides</artifactId>
    <version>v1-rev${rev}</version>
</dependency>
```

--------------------------------

### Get Presentation Slides using Slides API (JavaScript)

Source: https://developers.google.com/workspace/slides/api/quickstart/nodejs_hl=ru

Retrieves a Google Slides presentation by its ID and logs the number of slides and elements within each slide. This function requires the presentation ID as input and uses the Slides API client. It handles cases where no slides are found.

```javascript
const result = await slidesApi.presentations.get({
    presentationId: '1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc',
  });
  const slides = result.data.slides;
  if (!slides || slides.length === 0) {
    console.log('No slides found.');
    return;
  }
  // Print the number of slides.
  console.log('The presentation contains %s slides:', slides.length);
  // Print the number of elements in each slide.
  (result.data.slides ?? []).forEach((slide, i) => {
    console.log(

```

--------------------------------

### GET /v1/presentations/{presentationId}

Source: https://developers.google.com/workspace/slides/api/quickstart/python_hl=ru

Retrieves a read-only copy of the presentation, including slide names and page element structure. This allows you to inspect the content of a Google Slides presentation.

```APIDOC
## GET /v1/presentations/{presentationId}

### Description
Retrieves a read-only copy of the presentation, including slide names and page element structure. This allows you to inspect the content of a Google Slides presentation.

### Method
GET

### Endpoint
/v1/presentations/{presentationId}

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to retrieve.

### Request Example
```json
{
  "example": "GET https://slides.googleapis.com/v1/presentations/PRESENTATION_ID"
}
```

### Response
#### Success Response (200)
- **presentationId** (string) - The ID of the presentation.
- **slides** (array) - A list of slides within the presentation. Each slide object contains details about its page elements.
  - **pageElements** (array) - A list of page elements on the slide.

#### Response Example
```json
{
  "example": "{\n  \"presentationId\": \"PRESENTATION_ID\",\n  \"slides\": [\n    {\n      \"pageElements\": [\n        {\n          \"objectId\": \"element_id_1\",\n          \"element_type\": \"TEXT\",\n          \"text\": {\n            \"text_content\": \"Slide 1 Content\"\n          }\n        }\n      ]\n    },\n    {\n      \"pageElements\": [\n        {\n          \"objectId\": \"element_id_2\",\n          \"element_type\": \"IMAGE\",\n          \"image\": {\n            \"content_url\": \"http://example.com/image.png\"\n          }\n        }\n      ]\n    }\n  ]\n}"
}
```
```

--------------------------------

### List Google Drive Presentation Files using HTTP

Source: https://developers.google.com/workspace/slides/api/samples/presentation_hl=fr

This example shows how to list existing Google Slides presentation files stored in Google Drive using an HTTP GET request to the Google Drive API. It filters files by the presentation MIME type and specifies the fields to return, such as the file ID, name, and a web view link. This method leverages the Google Drive API as the Slides API does not have a direct file listing method.

```HTTP
GET https://www.googleapis.com/drive/v3/files?q="mimeType=application/vnd.google-apps.presentation"&fields=files(id,name,webViewLink)
```

--------------------------------

### GET /v1/presentations/{presentationId}?fields={fields}

Source: https://developers.google.com/workspace/slides/api/guides/field-masks_hl=zh-cn

Retrieve a presentation resource, limiting the returned fields using a field mask.

```APIDOC
## GET /v1/presentations/{presentationId}

### Description
Retrieves a specific presentation, allowing you to specify which fields of the presentation resource to return using a field mask in the `fields` query parameter. This is useful for optimizing performance by only fetching the data you need.

### Method
GET

### Endpoint
`https://slides.googleapis.com/v1/presentations/{presentationId}`

### Parameters
#### Query Parameters
- **fields** (string) - Required - A comma-separated list of fields to include in the response. The format is similar to the JSON encoding of a FieldMask.

### Request Example
```
GET https://slides.googleapis.com/v1/presentations/presentationId?fields=slides.pageElements(objectId,size,transform)
```

### Response
#### Success Response (200)
- **slides** (array) - Contains slide objects, with `pageElements` including `objectId`, `size`, and `transform` as specified in the field mask.

#### Response Example
```json
{
  "slides": [
    {
      "pageElements": [
        {
          "objectId": "OBJECT_ID",
          "size": {
            "width": {
              "magnitude": 3000000,
              "unit": "EMU"
            },
            "height": {
              "magnitude": 3000000,
              "unit": "EMU"
            }
          },
          "transform": {
            "scaleX": 1,
            "scaleY": 1,
            "translateX": 311708,
            "translateY": 744575,
            "unit": "EMU"
          }
        }
      ]
    }
  ]
}
```
```

--------------------------------

### Google Slides API Recipes Overview

Source: https://developers.google.com/workspace/slides/api/samples_hl=de

This section lists various 'recipes' that show how to express common actions in Google Slides as Slides API requests. These examples are presented as HTTP requests for language neutrality, with further guidance on implementing them in specific languages using client libraries.

```APIDOC
## Google Slides API Recipes

### Description
The recipes in this section demonstrate how to express common actions in Google Slides as Slides API requests. These are presented as language-neutral HTTP requests, with further instructions available for implementing them using Google API client libraries in various languages.

### Categories

*   **Simple Reads**: Recipes showing common methods for reading information from a presentation.
*   **Basic Writes**: Recipes demonstrating common methods for writing to a presentation.
*   **Element Operations**: Recipes detailing frequent tasks for creating and editing page elements.
*   **Presentation Operations**: Recipes illustrating how to create and edit a presentation.
*   **Slide Operations**: Recipes showing how to create, move, and delete slides within a presentation.
*   **Table Operations**: Recipes describing how to create and edit tables on a slide.
*   **Transformation Operations**: Recipes showing how to resize and reposition elements on a slide.

### Best Practices

*   **Batch Updates**: Use the `presentations.batchUpdate` method whenever possible to bundle multiple update requests into a single method call. This reduces HTTP overhead, minimizes request count, limits presentation revisions, and ensures atomic application of changes.
*   **Field Masks**: Utilize field masks when reading and updating presentations, pages, and page elements to further enhance performance.
```

--------------------------------

### Google Slides API - Overview

Source: https://developers.google.com/workspace/slides/api/samples_hl=zh-tw

This section provides a series of example applications and 'how-to' recipes that demonstrate how to translate expected Google Slides actions into Google Slides API requests. These examples are presented in the form of HTTP requests, making them language-agnostic.

```APIDOC
## Google Slides API - Examples Overview

### Description
This section provides a series of example applications and 'how-to' recipes that demonstrate how to translate expected Google Slides actions into Google Slides API requests. These examples are presented in the form of HTTP requests, making them language-agnostic.

### Key Concepts
- **Batch Updates**: Whenever possible, use the `presentations.batchUpdate` method to bind multiple update requests into a single method call. This reduces client HTTP overhead, query counts, and minimizes presentation revisions while atomically applying all changes.
- **Field Masks**: For further performance improvements, use field masks when reading and updating presentations, pages, and page elements.
```

--------------------------------

### Esempio Node.js per leggere presentazioni di Google Slides

Source: https://developers.google.com/workspace/slides/api/quickstart/nodejs_hl=it

Questo codice Node.js si autentica con Google utilizzando un ID client OAuth 2.0 e accede all'API Google Slides per recuperare e visualizzare informazioni sulle slide di una presentazione specificata. Richiede un file 'credentials.json' per l'autenticazione.

```javascript
import path from 'node:path';
import process from 'node:process';
import {authenticate} from '@google-cloud/local-auth';
import {google} from 'googleapis';

// The scope for reading presentations.
const SCOPES = ['https://www.googleapis.com/auth/presentations.readonly'];
// The path to the credentials file.
const CREDENTIALS_PATH = path.join(process.cwd(), 'credentials.json');

/**
 * Prints the number of slides and elements in a sample presentation.
 * @see https://docs.google.com/presentation/d/1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc/edit
 */
async function listSlides() {
  // Authenticate with Google and get an authorized client.
  const auth = await authenticate({
    scopes: SCOPES,
    keyfilePath: CREDENTIALS_PATH,
  });

  // Create a new Slides API client.
  const slidesApi = google.slides({version: 'v1', auth});
  // Get the presentation data.
  const result = await slidesApi.presentations.get({
    presentationId: '1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc',
  });
  const slides = result.data.slides;
  if (!slides || slides.length === 0) {
    console.log('No slides found.');
    return;
  }
  // Print the number of slides.
  console.log('The presentation contains %s slides:', slides.length);
  // Print the number of elements in each slide.
  (result.data.slides ?? []).forEach((slide, i) => {
    console.log(
      '- Slide #%s contains %s elements.', i + 1, 
      slide?.pageElements?.length ?? 0
    );
  });
}
await listSlides();

```

--------------------------------

### GET /v1/presentations/{presentationId}?fields=slides.objectId

Source: https://developers.google.com/workspace/slides/api/samples/reading_hl=fr

Retrieves a list of all slide object IDs within a presentation. These IDs can be used to reference specific slides in subsequent API calls.

```APIDOC
## GET /v1/presentations/{presentationId}?fields=slides.objectId

### Description
Retrieves a list of all slide object IDs within a presentation. These IDs can be used to reference specific slides in subsequent API calls. You can obtain master and layout page object IDs similarly using `fields=masters.objectId` and `fields=layout.objectId`.

### Method
GET

### Endpoint
`https://slides.googleapis.com/v1/presentations/PRESENTATION_ID?fields=slides.objectId`

### Parameters
#### Path Parameters
- **PRESENTATION_ID** (string) - Required - The ID of the presentation.

#### Query Parameters
- **fields** (string) - Required - Specifies the fields to return, in this case `slides.objectId`.

### Request Example
```
GET https://slides.googleapis.com/v1/presentations/1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc?fields=slides.objectId
```

### Response
#### Success Response (200)
- **slides** (array) - A list of slide objects, each containing an `objectId`.
  - **objectId** (string) - The unique ID of the slide.

#### Response Example
```json
{
  "slides": [
    {
      "objectId": "ge63a4b4_1_0"
    },
    {
      "objectId": "ge63a4b4_1_9"
    },
    {
      "objectId": "ge63a4b4_1_23"
    },
    {
      "objectId": "ge63a4b4_1_35"
    },
    {
      "objectId": "ge63a4b4_1_43"
    }
  ]
}
```
```

--------------------------------

### GET /v1/presentations/{presentationId}/pages/{pageId}?fields=pageElements.objectId

Source: https://developers.google.com/workspace/slides/api/samples/reading_hl=es

Retrieves a list of object IDs for all page elements on a specific page. This is useful for interacting with individual elements within a slide.

```APIDOC
## GET /v1/presentations/{presentationId}/pages/{pageId}?fields=pageElements.objectId

### Description
Retrieves a list of object IDs for all page elements on a specific page. These IDs can be used to reference and manipulate individual elements within a slide.

### Method
GET

### Endpoint
`https://slides.googleapis.com/v1/presentations/PRESENTATION_ID/pages/PAGE_ID?fields=pageElements.objectId`

### Parameters
#### Path Parameters
- **PRESENTATION_ID** (string) - Required - The ID of the presentation.
- **PAGE_ID** (string) - Required - The ID of the page (slide) from which to retrieve elements.

#### Query Parameters
- **fields** (string) - Optional - Specifies the fields to return, in this case `pageElements.objectId`.

### Request Example
```http
GET https://slides.googleapis.com/v1/presentations/1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc/pages/ge63a4b4_1_0?fields=pageElements.objectId
```

### Response
#### Success Response (200)
- **pageElements** (array) - A list of page elements, each containing an `objectId`.
  - **objectId** (string) - The unique identifier for the page element.

#### Response Example
```json
{
  "pageElements": [
    {
      "objectId": "ge63a4b4_1_5"
    },
    {
      "objectId": "ge63a4b4_1_6"
    },
    {
      "objectId": "ge63a4b4_1_7"
    },
    {
      "objectId": "ge63a4b4_1_8"
    }
  ]
}
```
```

--------------------------------

### Install Google Slides API Client Library for Java (Gradle)

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=zh-tw

Add the Google API client library for Java to your project's build.gradle file to interact with the Google Slides API. This enables language integration, enhanced security, and support for authorized calls.

```gradle
compile('com.google.apis:google-api-services-slides:v1-rev123-1.23.0') { exclude group: 'org.apache.httpcomponents' }
```

--------------------------------

### Iterate Slides in Go using Google Slides API

Source: https://developers.google.com/workspace/slides/api/quickstart/go_hl=ru

Этот фрагмент кода демонстрирует, как перебирать слайды в презентации Google Slides и выводить количество элементов на каждом слайде. Он использует библиотеку Google API для Go и предполагает, что у вас есть объект 'presentation', представляющий собой презентацию Google Slides.

```go
for i, slide := range presentation.Slides {
		fmt.Printf("- Slide #%d contains %d elements.\n", 
			(i + 1),
			len(slide.PageElements))
	}
```

--------------------------------

### Get Presentation Details with Google Slides API (JavaScript)

Source: https://developers.google.com/workspace/slides/api/quickstart/apps-script

This snippet demonstrates how to fetch a Google Slides presentation using its ID and then iterate through its slides to log the number of slides and the elements within each slide. It utilizes the Slides API and includes basic error handling.

```javascript
const presentationId = '1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc';
try {
  // Gets the specified presentation using presentationId
  const presentation = Slides.Presentations.get(presentationId);
  const slides = presentation.slides;
  // Print the number of slides and elements in presentation
  console.log('The presentation contains %s slides:', slides.length);
  for (let i = 0; i < slides.length; i++) {
    console.log('- Slide # %s contains %s elements.', i + 1, slides[i].pageElements.length);
  }
} catch (err) {
  // Handle error
}
```

--------------------------------

### Transformations and Web Elements Guide

Source: https://developers.google.com/workspace/slides/api/concepts/transforms_hl=zh-tw

This guide explains the fundamental concepts behind transformations (moving, rotating, scaling, and shearing) of page elements, with a focus on affine transformations and their operations.

```APIDOC
## Transformations and Web Elements

### Description
This section explains how transformations and size attributes control the visual appearance of web elements in Google Slides. It focuses on affine transformations and their operations, which are used to move, rotate, scale, and shear elements.

### Method
N/A (Informational Guide)

### Endpoint
N/A (Informational Guide)

### Parameters
N/A

### Request Example
N/A

### Response
N/A

## Getting Started with the Google Slides UI

### Description
While matrix arithmetic for transformations can be powerful, you can simplify specifying transformations and sizes by using the Google Slides UI. This involves creating elements, adjusting them visually, and then reading their size and transform properties.

### Method
N/A (UI-based workflow)

### Endpoint
N/A (UI-based workflow)

### Parameters
N/A

### Request Example
N/A

### Response
N/A

## Affine Transformation Matrix

### Description
This section describes the 2D affine transformation matrix used in graphics libraries to control scaling, rotation, shearing, reflection, and translation of elements. In the Slides API, the transform for page elements is represented by a 3x3 matrix.

### Method
N/A (Informational)

### Endpoint
N/A (Informational)

### Parameters
- **scale_x** (number) - Scaling factor for the x-axis.
- **scale_y** (number) - Scaling factor for the y-axis.
- **shear_x** (number) - Shear factor for the x-axis.
- **shear_y** (number) - Shear factor for the y-axis.
- **translate_x** (number) - Translation along the x-axis, specified in points (pt) or English Metric Units (EMU).
- **translate_y** (number) - Translation along the y-axis, specified in points (pt) or English Metric Units (EMU).

### Request Example
```
A=[scale_x shear_x translate_x
 shear_y scale_y translate_y
 0       0       1    ]
```

### Response
#### Success Response (200)
N/A (Informational)

#### Response Example
N/A

## Calculating Visual Size

### Description
To determine the visual (rendered) size of a web element, you must consider both the size and transform properties. This involves using the transformation matrix to map the element's boundaries and calculate the rendered size.

### Method
N/A (Informational)

### Endpoint
N/A (Informational)

### Parameters
N/A

### Request Example
N/A

#### Mapping a Point
To map a specific point (x, y) using the transformation matrix, convert the point to a vector [x, y, 1] and perform matrix multiplication.

```
p′=Ap
[x′
y′
1
]
=
[scale_x shear_x translate_x
 shear_y scale_y translate_y
 0       0       1    ]

[
x
y
1
]
```

Resulting coordinates for the new point p':
`x′ = (scale_x × x) + (shear_x × y) + translate_x`
`y′ = (scale_y × y) + (shear_y × x) + translate_y`

#### Calculating Boundaries
To determine the rendered size of an element's bounding box after transformations (shearing and scaling):

`width′ = (scale_x × width) + (shear_x × height)`
`height′ = (scale_y × height) + (shear_y × width)`

### Response
N/A

## Limitations

### Description
This section outlines limitations regarding size and position fields for specific web element types in the Google Slides API. Some fields may not be compatible with certain elements like videos or tables.

### Method
N/A (Informational)

### Endpoint
N/A (Informational)

### Parameters
N/A

### Request Example
N/A

### Response
#### Success Response (200)
- **Translation** (✔ for Shape, Video, Table)
- **Scale** (✔ for Shape, Video; ✘ for Table*)
- **Shear** (✔ for Shape; ✘ for Video, Table)

*Note: To update dimensions for table rows and columns, use `UpdateTableRowPropertiesRequest` and `UpdateTableColumnPropertiesRequest`.

Unexpected results may occur if a web element has a shear effect. All limitations are subject to change. Refer to the Google Slides API for the most current information.
```

--------------------------------

### Google Slides API - Log Slides and Elements

Source: https://developers.google.com/workspace/slides/api/quickstart/apps-script_hl=es

This script demonstrates how to create a Google Slides API service object and log the number of slides and elements in a sample presentation.

```APIDOC
## GET /v1/presentations/{presentationId}

### Description
Retrieves a presentation, including all slides and elements within the presentation. This method is part of the Google Slides API.

### Method
GET

### Endpoint
`https://slides.googleapis.com/v1/presentations/{presentationId}`

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to retrieve.

### Request Example
```json
{
  "example": "Not applicable for GET request, but the presentationId is part of the URL."
}
```

### Response
#### Success Response (200)
- **presentation** (object) - Contains the presentation's content, including slides and page elements.
  - **slides** (array) - An array of slide objects.
    - **pageElements** (array) - An array of page elements within a slide.

#### Response Example
```json
{
  "presentation": {
    "presentationId": "1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc",
    "slides": [
      {
        "pageElements": [
          {
            "objectId": "...', // Elements within the slide
            "elementProperties": { ... }
          }
        ]
      }
    ]
  }
}
```

## Google Apps Script - `logSlidesAndElements` function

### Description
This Google Apps Script function uses the Slides API to get a specific presentation, then logs the total number of slides and the number of elements on each slide to the script's execution log.

### Method
Apps Script (JavaScript-like)

### Endpoint
Not directly applicable as it calls the Slides API.

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to analyze. In this example, it's hardcoded as `'1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc'`.

### Request Body
Not applicable.

### Request Example
```javascript
// Inside Google Apps Script editor:
function logSlidesAndElements() {
  const presentationId = '1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc';
  try {
    const presentation = Slides.Presentations.get(presentationId);
    const slides = presentation.slides;
    console.log('The presentation contains %s slides:', slides.length);
    for ( let i = 0; i < slides.length; i++) {
      console.log('- Slide # %s contains %s elements.', i + 1, slides[i].pageElements.length);
    }
  } catch (err) {
    console.log('Failed to found Presentation with error %s', err.message);
  }
}
```

### Response
#### Success Response (Console Log)
- The script logs messages to the Google Apps Script execution log indicating the number of slides and elements per slide.

#### Response Example (Console Output)
```
'The presentation contains 3 slides:'
'- Slide # 1 contains 5 elements.'
'- Slide # 2 contains 2 elements.'
'- Slide # 3 contains 8 elements.'
```

#### Error Response (Console Log)
- If the presentation cannot be retrieved, an error message is logged.

#### Error Response Example (Console Output)
```
'Failed to found Presentation with error Permission denied: we are unable to access the presentation'
```
```

--------------------------------

### Node.js Quickstart for Google Slides API

Source: https://developers.google.com/workspace/slides/api/quickstart/nodejs_hl=es-419

A Node.js script to authenticate with Google services using local credentials and retrieve information about slides in a Google Slides presentation. It requires a 'credentials.json' file and specifies read-only access scopes.

```javascript
import path from 'node:path';
import process from 'node:process';
import {authenticate} from '@google-cloud/local-auth';
import {google} from 'googleapis';

// The scope for reading presentations.
const SCOPES = ['https://www.googleapis.com/auth/presentations.readonly'];
// The path to the credentials file.
const CREDENTIALS_PATH = path.join(process.cwd(), 'credentials.json');

/**
 * Prints the number of slides and elements in a sample presentation.
 * @see https://docs.google.com/presentation/d/1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc/edit
 */
async function listSlides() {
  // Authenticate with Google and get an authorized client.
  const auth = await authenticate({
    scopes: SCOPES,
    keyfilePath: CREDENTIALS_PATH,
  });

  // Create a new Slides API client.
  const slidesApi = google.slides({version: 'v1', auth});
  // Get the presentation data.
  const result = await slidesApi.presentations.get({
    presentationId: '1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc',
  });
  const slides = result.data.slides;
  if (!slides || slides.length === 0) {
    console.log('No slides found.');
    return;
  }
  // Print the number of slides.
  console.log('The presentation contains %s slides:', slides.length);
  // Print the number of elements in each slide.
  (result.data.slides ?? []).forEach((slide, i) => {
    console.log(
      '- Slide #${i + 1} contains ${slide?.pageElements?.length ?? 0}} elements.',
    );
  });
}
await listSlides();

```

--------------------------------

### Configure Gradle Build for Slides API

Source: https://developers.google.com/workspace/slides/api/quickstart/java_hl=zh-cn

Defines the build configuration for the Java project using Gradle. It specifies plugins, main class, Java compatibility, repositories, and dependencies required for the Google Slides API, including the Google API client, OAuth client, and Slides API service library.

```gradle
apply plugin: 'java'
apply plugin: 'application'

mainClassName = 'SlidesQuickstart'
sourceCompatibility = 11
targetCompatibility = 11
version = '1.0'

repositories {
    mavenCentral()
}

dependencies {
    implementation 'com.google.api-client:google-api-client:2.0.0'
    implementation 'com.google.oauth-client:google-oauth-client-jetty:1.34.1'
    implementation 'com.google.apis:google-api-services-slides:v1-rev20220722-2.0.0'
}

```

--------------------------------

### GET /v1/presentations/{presentationId}/pages/{pageId}?fields=pageElements.shape

Source: https://developers.google.com/workspace/slides/api/samples/reading_hl=es

This endpoint retrieves a list of all `Shapes` from a specified page within a presentation. You can filter the results further by specifying additional `fields`.

```APIDOC
## GET /v1/presentations/{presentationId}/pages/{pageId}?fields=pageElements.shape

### Description
Retrieves a list of all `Shapes` from a specific page in a presentation. You can specify which page elements to retrieve using the `fields` parameter.

### Method
GET

### Endpoint
`https://slides.googleapis.com/v1/presentations/{PRESENTATION_ID}/pages/{PAGE_ID}`

### Query Parameters
- **fields** (string) - Optional - Specifies the page elements to retrieve. For example, `pageElements.shape` returns only shape information.

### Request Example
```
GET https://slides.googleapis.com/v1/presentations/PRESENTATION_ID/pages/PAGE_ID?fields=pageElements.shape
```

### Response
#### Success Response (200)
- **pageElements** (array) - An array containing page elements. Each element may have a `shape` object if it's a shape.

#### Response Example
```json
{
  "pageElements": [
    {},
    {},
    {
      "shape": {
        "shapeProperties": {
          "outline": {
            "dashStyle": "SOLID",
            "outlineFill": {
              "solidFill": {
                "alpha": 1,
                "color": {
                  "rgbColor": {}
                }
              }
            },
            "propertyState": "NOT_RENDERED",
            "weight": {
              "magnitude": 9525,
              "unit": "EMU"
            }
          },
          "shadow": {
            "alignment": "BOTTOM_LEFT",
            "alpha": 1,
            "blurRadius": {
              "unit": "EMU"
            },
            "color": {
              "rgbColor": {}
            },
            "propertyState": "NOT_RENDERED",
            "rotateWithShape": false,
            "transform": {
              "scaleX": 1,
              "scaleY": 1,
              "unit": "EMU"
            },
            "type": "OUTER"
          },
          "shapeBackgroundFill": {
            "propertyState": "NOT_RENDERED",
            "solidFill": {
              "alpha": 1,
              "color": {
                "rgbColor": {
                  "blue": 1,
                  "green": 1,
                  "red": 1
                }
              }
            }
          }
        },
        "shapeType": "TEXT_BOX",
        "text": {
          "textElements": [
            {
              "endIndex": 11,
              "paragraphMarker": {
                "style": {
                  "alignment": "START",
                  "direction": "LEFT_TO_RIGHT",
                  "indentEnd": {
                    "unit": "PT"
                  },
                  "indentFirstLine": {
                    "unit": "PT"
                  },
                  "indentStart": {
                    "unit": "PT"
                  },
                  "lineSpacing": 100,
                  "spaceAbove": {
                    "unit": "PT"
                  },
                  "spaceBelow": {
                    "unit": "PT"
                  },
                  "spacingMode": "COLLAPSE_LISTS"
                }
              }
            },
            {
              "endIndex": 11,
              "textRun": {
                "content": "Baby Album\n",
                "style": {
                  "backgroundColor": {},
                  "baselineOffset": "NONE",
                  "bold": false,
                  "fontFamily": "Arial",
                  "fontSize": {
                    "magnitude": 14,
                    "unit": "PT"
                  },
                  "foregroundColor": {
                    "opaqueColor": {
                      "rgbColor": {}
                    }
                  },
                  "italic": false,
                  "smallCaps": false,
                  "strikethrough": false,
                  "underline": false
                }
              }
            }
          ]
        }
      }
    },
    ...
  ]
}
```
```

--------------------------------

### Java: Get Slides and Elements Count from Presentation

Source: https://developers.google.com/workspace/slides/api/quickstart/java

This Java code snippet uses the Google Slides API to retrieve a presentation by its ID. It then iterates through each slide to count and print the number of page elements present. This requires the Google Slides API client library for Java and authentication credentials.

```Java
String presentationId = "1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc";
Presentation response = service.presentations().get(presentationId).execute();
List<Page> slides = response.getSlides();

System.out.printf("The presentation contains %s slides:\n", slides.size());
for (int i = 0; i < slides.size(); i++) {
  System.out.printf("- Slide #%s contains %s elements.\n", i + 1,
      slides.get(i).getPageElements().size());
}
```

--------------------------------

### SlidesCreateImage Snippet Structure (PHP)

Source: https://developers.google.com/workspace/slides/api/guides/add-image

This PHP code snippet provides the basic structure for creating an image using the Google Slides API. It includes the necessary `use` statements for the Google Client and Drive service. The full implementation would involve constructing the batch update request and handling the response, similar to the JavaScript example.

```php
<?php
use Google\Client;
use Google\Service\Drive;
```

--------------------------------

### Slides API Authentication and Initialization

Source: https://developers.google.com/workspace/slides/api/quickstart/javascript_hl=ru

Detailed JavaScript functions for initializing the Google API client library, handling user authentication via Google Identity Services, and managing authorization scopes.

```APIDOC
## Google Slides API Authentication and Initialization

### Description
These JavaScript functions manage the initialization of the Google API client and Google Identity Services, enabling user authentication and token management for accessing the Slides API.

### Method
N/A (Client-side JavaScript functions)

### Endpoint
N/A

### Parameters
#### Path Parameters
N/A

#### Query Parameters
N/A

#### Request Body
N/A

### Request Example
```javascript
// Example of initializing the API client
gapi.load('client', initializeGapiClient);

// Example of initializing the token client
tokenClient = google.accounts.oauth2.initTokenClient({
  client_id: CLIENT_ID,
  scope: SCOPES,
  callback: '', // defined later
});
```

### Response
#### Success Response (200)
N/A

#### Response Example
N/A
```

--------------------------------

### Create Image Snippet in JavaScript | Slides API

Source: https://developers.google.com/workspace/slides/api/guides/add-image

This JavaScript code snippet is part of a larger example demonstrating how to create an image in a Google Slides presentation. It is located in the slides/snippets/slides_create_image.js file and is intended to be used with the Google Slides API.

```javascript
// JavaScript code for creating an image in Google Slides would go here.
// This snippet is a placeholder indicating the file path and purpose.
```

--------------------------------

### GET /v1/presentations/{presentationId}

Source: https://developers.google.com/workspace/slides/api/samples/reading_hl=it

Retrieves a list of all slide object IDs from a presentation. These IDs can be used to reference specific slides in subsequent API requests. You can also retrieve master and layout object IDs using appropriate `fields` parameters.

```APIDOC
## GET /v1/presentations/{presentationId}

### Description
Retrieves a list of all slide object IDs from a presentation. These IDs can be used to reference specific slides in subsequent API requests. You can also retrieve master and layout object IDs using appropriate `fields` parameters.

### Method
GET

### Endpoint
`https://slides.googleapis.com/v1/presentations/PRESENTATION_ID?fields=slides.objectId`

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation.

#### Query Parameters
- **fields** (string) - Optional - Specifies the fields to return, e.g., `slides.objectId`, `masters.objectId`, `layout.objectId`.

### Request Example
```http
GET https://slides.googleapis.com/v1/presentations/1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc?fields=slides.objectId
```

### Response
#### Success Response (200)
- **slides** (array) - A list of slide objects, each containing an `objectId`.
  - **objectId** (string) - The unique identifier for the slide.

#### Response Example
```json
{
  "slides": [
    {
      "objectId": "ge63a4b4_1_0"
    },
    {
      "objectId": "ge63a4b4_1_9"
    },
    {
      "objectId": "ge63a4b4_1_23"
    },
    {
      "objectId": "ge63a4b4_1_35"
    },
    {
      "objectId": "ge63a4b4_1_43"
    }
  ]
}
```
```

--------------------------------

### Google Slides API - Enable API

Source: https://developers.google.com/workspace/slides/api/quickstart/go_hl=zh-tw

Before you can use the Google Slides API, you need to enable it in your Google Cloud project. You can enable one or more APIs in a single Google Cloud project.

```APIDOC
## Enable Google Slides API

### Description
Enable the Google Slides API within your Google Cloud project.

### Method
N/A (This is a console action)

### Endpoint
N/A

### Parameters
N/A

### Request Example
N/A

### Response
N/A

**Action:** Navigate to the Google Cloud Console and enable the Google Slides API.
```

--------------------------------

### GET /v1/presentations/{presentationId}

Source: https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations/response

Retrieves the presentation at the given ID. This method supports presentation metadata retrieval only. Callers should be aware that a presentation's metadata is not an exhaustive list of all the content of a presentation. For example, the metadata does not indicate the presence of text within a table.

```APIDOC
## GET /v1/presentations/{presentationId}

### Description
Retrieves the presentation at the given ID. This method supports presentation metadata retrieval only. Callers should be aware that a presentation's metadata is not an exhaustive list of all the content of a presentation. For example, the metadata does not indicate the presence of text within a table.

### Method
GET

### Endpoint
/v1/presentations/{presentationId}

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation.

### Request Example
(No request body for GET requests)

### Response
#### Success Response (200)
- **presentation** (Presentation) - The presentation.

#### Response Example
```json
{
  "presentation": {
    "presentationId": "string",
    "slides": [
      {
        "pageId": "string",
        "pageType": "SLIDE",
        "slideProperties": {
          "title": "string",
          "layoutUrl": "string",
          "themeColor": {
            "rgbColor": {
              "red": 0.0,
              "green": 0.0,
              "blue": 0.0
            }
          }
        },
        "shapes": {
          "shapeId": "string",
          "shapeType": "TEXT_BOX",
          "text": {
            "textElements": [
              {
                "textRun": {
                  "content": "string",
                  "style": {
                    "fontFamily": "string"
                  }
                }
              }
            ]
          }
        }
      }
    ]
  }
}
```
```

--------------------------------

### .NET Client Library Installation

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=bn

Information on obtaining and using the Google Slides API client library for .NET projects.

```APIDOC
## .NET Client Library Installation

### Description
This page contains information on getting started with the Google Slides API using the Google API Client Library for .NET. You can install the necessary libraries via NuGet Package Manager.

### Library Download
Install the Google.Apis.* NuGet package:

```bash
Install-Package Google.Apis.Slides.v1
```

### Further Information
* [Browse .NET reference documentation for the Google Slides API.](link-to-dotnet-reference)
* [Read the developer's guide for the Google API Client Library for .NET.](link-to-dotnet-guide)
```

--------------------------------

### Google Slides API - Configure OAuth Consent Screen

Source: https://developers.google.com/workspace/slides/api/quickstart/go_hl=zh-tw

If you are completing this quickstart with a new Google Cloud project, configure the OAuth consent screen. If you have already completed this step for your Cloud project, skip to the next section.

```APIDOC
## Configure OAuth Consent Screen

### Description
Set up the OAuth consent screen for your application in the Google Cloud Console. This involves providing application details and user support information.

### Method
N/A (This is a console action)

### Endpoint
N/A

### Parameters
N/A

### Request Example
N/A

### Response
N/A

**Steps:**
1. Go to 'Menu' > **Google Auth platform** > 'Branding'.
2. Configure 'App name', 'User support email'.
3. Select 'External' for 'Target audience' (or 'Internal' if for internal use only).
4. Provide a contact email for project change notifications.
5. Accept the Google API Services: User Data Policy.
6. Click 'Create'.
```

--------------------------------

### Agregar biblioteca cliente de Java (Maven) a pom.xml

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=es-419

Instala la biblioteca cliente de la API de Google Slides para Java en tu proyecto Maven agregando la dependencia especificada a tu archivo pom.xml.

```xml
<dependency>
    <groupId>com.google.apis</groupId>
    <artifactId>google-api-services-slides</artifactId>
    <version>v1-rev20220715</version>
</dependency>
```

--------------------------------

### Duplicate Presentation and Replace Text in Google Slides (PHP)

Source: https://developers.google.com/workspace/slides/api/guides/merge_hl=ko

This PHP snippet demonstrates how to duplicate a template presentation and replace placeholder text using the Google Slides API. It leverages the Drive API for copying the presentation and the Slides API for batch text replacements. Ensure you have the Google Cloud client libraries for PHP installed.

```php
<?php
use Google\Client;
use Google\Service\Drive;
use Google\Service\Slides;
use Google\Service\Slides\Request;

function textMerging($templatePresentationId, $dataSpreadsheetId)
{

    /* Load pre-authorized user credentials from the environment.
       TODO(developer) - See https://developers.google.com/identity for
        guides on implementing OAuth2 for your application. */
    $client = new Google\Client();
    $client->useApplicationDefaultCredentials();
    $client->addScope(Google\Service\Drive::DRIVE);
    $slidesService = new Google_Service_Slides($client);
    $driveService = new Google_Service_Drive($client);
    $sheetsService = new Google_Service_Sheets($client);
    try {
        $responses = array();
        // Use the Sheets API to load data, one record per row.
        $dataRangeNotation = 'Customers!A2:M6';
        $sheetsResponse =
            $sheetsService->spreadsheets_values->get($dataSpreadsheetId, $dataRangeNotation);
        $values = $sheetsResponse['values'];

        // For each record, create a new merged presentation.
        foreach ($values as $row) {
            $customerName = $row[2];     // name in column 3
            $caseDescription = $row[5];  // case description in column 6
            $totalPortfolio = $row[11];  // total portfolio in column 12

            // Duplicate the template presentation using the Drive API.
            $copy = new Google_Service_Drive_DriveFile(array(
                'name' => $customerName . ' presentation'
            ));
            $driveResponse = $driveService->files->copy($templatePresentationId, $copy);
            $presentationCopyId = $driveResponse->id;

            // Create the text merge (replaceAllText) requests for this presentation.
            $requests = array();
            $requests[] = new Google_Service_Slides_Request(array(
                'replaceAllText' => array(
                    'containsText' => array(
                        'text' => '{{customer-name}}',
                        'matchCase' => true
                    ),
                    'replaceText' => $customerName
                )
            ));
            $requests[] = new Google_Service_Slides_Request(array(
                'replaceAllText' => array(
                    'containsText' => array(
                        'text' => '{{case-description}}',
                        'matchCase' => true
                    ),
                    'replaceText' => $caseDescription
                )
            ));
            $requests[] = new Google_Service_Slides_Request(array(
                'replaceAllText' => array(
                    'containsText' => array(
                        'text' => '{{total-portfolio}}',
                        'matchCase' => true
                    ),
                    'replaceText' => $totalPortfolio
                )
            ));

            // Execute the requests to replace the placeholder text.
            $batchUpdateResponse = $slidesService->presentations->batchUpdate($presentationCopyId, new Google_Service_Slides_BatchUpdatePresentationRequest(array(
                'requests' => $requests
            )));
            $result = $batchUpdateResponse;

            // Count the total number of replacements made.
            $numReplacements = 0;
            foreach ($result->getReplies() as $reply) {
                if ($reply->getReplaceAllText() && $reply->getReplaceAllText()->getOccurrencesChanged()) {
                    $numReplacements += $reply->getReplaceAllText()->getOccurrencesChanged();
                }
            }
            echo "Created presentation for {$customerName} with ID: {$presentationCopyId}\\n";
            echo "Replaced {$numReplacements} text instances.\\n";
        }
    } catch (Exception $e) {
        // TODO(developer) - Handle exception. Remove or modify as needed.
        echo 'Error performing text merge: ' . $e->getMessage();
    }
}
?>

```

--------------------------------

### Configure Gradle Dependencies for Slides API (Groovy)

Source: https://developers.google.com/workspace/slides/api/quickstart/java

This snippet configures the build.gradle file to include necessary dependencies for interacting with the Google Slides API using Java. It specifies the Google API client, OAuth client with Jetty for local server, and the Slides API service library. Ensure these dependencies are correctly set up for your project.

```groovy
sourceCompatibility = 11
targetCompatibility = 11
version = '1.0'

repositories {
    mavenCentral()
}

dependencies {
    implementation 'com.google.api-client:google-api-client:2.0.0'
    implementation 'com.google.oauth-client:google-oauth-client-jetty:1.34.1'
    implementation 'com.google.apis:google-api-services-slides:v1-rev20220722-2.0.0'
}
```

--------------------------------

### Create Google Slides API Client in Go

Source: https://developers.google.com/workspace/slides/api/quickstart/go_hl=ru

This snippet shows how to create an authenticated client for the Google Slides API using a previously obtained OAuth2 token. It utilizes the 'oauth2' package to configure the client with the token and context. This client can then be used to make requests to the Slides API.

```go
tok, err := getTokenFromWeb(config)
// ... handle error ...
saveToken(tokFile, tok)

return config.Client(context.Background(), tok)
```

--------------------------------

### Java Client Library Installation

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=bn

Instructions for adding the Google Slides API client library to your Java project using Maven or Gradle.

```APIDOC
## Java Client Library Installation

### Description
This section provides instructions for adding the Google API Client Library for Java to your project to interact with the Google Slides API. You can use either Maven or Gradle as your build environment.

### Maven
Add the following dependency to your `pom.xml` file:

```xml
<dependency>
    <groupId>com.google.apis</groupId>
    <artifactId>google-api-services-slides</artifactId>
    <version>LATEST_VERSION</version>
</dependency>
```

*See available versions on the [Maven Central Repository](https://mvnrepository.com/artifact/com.google.apis/google-api-services-slides).* 

### Gradle
Add the following dependency to your `build.gradle` file:

```gradle
compile 'com.google.apis:google-api-services-slides:LATEST_VERSION'
```

*See available versions on the [Maven Central Repository](https://mvnrepository.com/artifact/com.google.apis/google-api-services-slides).* 

### Further Information
* [Browse Javadoc reference for the Google Slides API.](link-to-javadoc)
* [Read the developer's guide for the Google API Client Library for Java.](link-to-java-guide)
```

--------------------------------

### Authenticate and Read Google Slides Presentation (Java)

Source: https://developers.google.com/workspace/slides/api/quickstart/java_hl=hi

This Java code snippet demonstrates how to authenticate with the Google Slides API using OAuth 2.0 installed applications flow. It loads credentials from 'credentials.json', sets up an HTTP transport, and builds a Slides service client. The code then retrieves a presentation by its ID and prints the number of slides and elements within each slide. Dependencies include Google API client libraries for Java. It takes a presentation ID as input and outputs the presentation's structure to the console.

```java
import com.google.api.client.auth.oauth2.Credential;
import com.google.api.client.extensions.java6.auth.oauth2.AuthorizationCodeInstalledApp;
import com.google.api.client.extensions.jetty.auth.oauth2.LocalServerReceiver;
import com.google.api.client.googleapis.auth.oauth2.GoogleAuthorizationCodeFlow;
import com.google.api.client.googleapis.auth.oauth2.GoogleClientSecrets;
import com.google.api.client.googleapis.javanet.GoogleNetHttpTransport;
import com.google.api.client.http.javanet.NetHttpTransport;
import com.google.api.client.json.JsonFactory;
import com.google.api.client.json.gson.GsonFactory;
import com.google.api.client.util.store.FileDataStoreFactory;
import com.google.api.services.slides.v1.Slides;
import com.google.api.services.slides.v1.SlidesScopes;
import com.google.api.services.slides.v1.model.Page;
import com.google.api.services.slides.v1.model.Presentation;
import java.io.FileNotFoundException;
import java.io.IOException;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.security.GeneralSecurityException;
import java.util.Collections;
import java.util.List;

public class SlidesQuickstart {
  private static final String APPLICATION_NAME = "Google Slides API Java Quickstart";
  private static final JsonFactory JSON_FACTORY = GsonFactory.getDefaultInstance();
  private static final String TOKENS_DIRECTORY_PATH = "tokens";

  /**
   * Global instance of the scopes required by this quickstart.
   * If modifying these scopes, delete your previously saved tokens/ folder.
   */
  private static final List<String> SCOPES =
      Collections.singletonList(SlidesScopes.PRESENTATIONS_READONLY);
  private static final String CREDENTIALS_FILE_PATH = "/credentials.json";

  /**
   * Creates an authorized Credential object.
   *
   * @param HTTP_TRANSPORT The network HTTP Transport.
   * @return An authorized Credential object.
   * @throws IOException If the credentials.json file cannot be found.
   */
  private static Credential getCredentials(final NetHttpTransport HTTP_TRANSPORT)
      throws IOException {
    // Load client secrets.
    InputStream in = SlidesQuickstart.class.getResourceAsStream(CREDENTIALS_FILE_PATH);
    if (in == null) {
      throw new FileNotFoundException("Resource not found: " + CREDENTIALS_FILE_PATH);
    }
    GoogleClientSecrets clientSecrets = 
        GoogleClientSecrets.load(JSON_FACTORY, new InputStreamReader(in));

    // Build flow and trigger user authorization request.
    GoogleAuthorizationCodeFlow flow = new GoogleAuthorizationCodeFlow.Builder(
        HTTP_TRANSPORT, JSON_FACTORY, clientSecrets, SCOPES) 
        .setDataStoreFactory(new FileDataStoreFactory(new java.io.File(TOKENS_DIRECTORY_PATH)))
        .setAccessType("offline")
        .build();
    LocalServerReceiver receiver = new LocalServerReceiver.Builder().setPort(8888).build();
    return new AuthorizationCodeInstalledApp(flow, receiver).authorize("user");
  }

  public static void main(String... args) throws IOException, GeneralSecurityException {
    // Build a new authorized API client service.
    final NetHttpTransport HTTP_TRANSPORT = GoogleNetHttpTransport.newTrustedTransport();
    Slides service = 
        new Slides.Builder(HTTP_TRANSPORT, JSON_FACTORY, getCredentials(HTTP_TRANSPORT))
            .setApplicationName(APPLICATION_NAME)
            .build();

    // Prints the number of slides and elements in a sample presentation:
    // https://docs.google.com/presentation/d/1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc/edit
    String presentationId = "1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc";
    Presentation response = service.presentations().get(presentationId).execute();
    List<Page> slides = response.getSlides();

    System.out.printf("The presentation contains %s slides:\n", slides.size());
    for (int i = 0; i < slides.size(); ++i) {
      System.out.printf("- Slide #%s contains %s elements.\n", i + 1, 
          slides.get(i).getPageElements().size());
    }
  }
}

```

--------------------------------

### Authenticate and Initialize Google Slides Client in Go

Source: https://developers.google.com/workspace/slides/api/quickstart/go

This Go code initializes the Google Slides API client. It reads credentials from 'credentials.json', configures the OAuth 2.0 flow with specified scopes, and obtains an authenticated HTTP client. Ensure 'credentials.json' exists and contains valid client secrets.

```go
func main() {
	ctx := context.Background()
	b, err := os.ReadFile("credentials.json")
	if err != nil {
		log.Fatalf("Unable to read client secret file: %v", err)
	}

	// If modifying these scopes, delete your previously saved token.json.
	config, err := google.ConfigFromJSON(b, "https://www.googleapis.com/auth/presentations.readonly")
	if err != nil {
		log.Fatalf("Unable to parse client secret file to config: %v", err)
	}
	client := getClient(config)

}
```

--------------------------------

### Markdown to Slides CLI

Source: https://developers.google.com/workspace/slides/api/samples_hl=pt-br

A command-line tool that generates presentations from markdown files. It allows exploration of the Slides API or forking the repository to customize output.

```APIDOC
## Markdown to Slides Command-Line Interface (CLI)

### Description
Generate presentations from markdown files using this command-line tool. It's a practical way to explore the Slides API or can be forked and modified for custom JavaScript application integration.

### Usage
[Details on how to install and run the CLI would be provided here, including example commands.]

### Features
*   Generates Google Slides presentations from markdown input.
*   Provides a starting point for exploring the Slides API.
*   Open-source and customizable.
```

--------------------------------

### Google Slides API Recipes for Common Actions

Source: https://developers.google.com/workspace/slides/api/samples_hl=hi

This section provides examples of common actions in Google Slides, translated into Google Slides API requests. These examples are presented as HTTP requests to be language-agnostic. Client libraries can be used to implement the specific API request protocols in a chosen language.

```HTTP
# Example: Creating a slide
POST https://slides.googleapis.com/v1/presentations/{presentationId}/batchUpdate
Content-Type: application/json

{
  "requests": [
    {
      "createSlide": {
        "objectId": "myNewSlideId",
        "slideLayoutReference": {
          "predefinedLayout": "TITLE_AND_BODY"
        }
      }
    }
  ]
}
```

```HTTP
# Example: Adding a shape and text
POST https://slides.googleapis.com/v1/presentations/{presentationId}:batchUpdate
Content-Type: application/json

{
  "requests": [
    {
      "createShape": {
        "objectId": "myShapeId",
        "shapeType": "TEXT_BOX",
        "elementProperties": {
          "pageId": "mySlideId",
          "size": {
            "height": {"magnitude": 100, "unit": "PT"},
            "width": {"magnitude": 200, "unit": "PT"}
          },
          "transform": {
            "scaleX": 1,
            "scaleY": 1,
            "translateX": 50,
            "translateY": 50,
            "unit": "PT"
          }
        }
      }
    },
    {
      "insertText": {
        "objectId": "myShapeId",
        "text": "Hello, Google Slides API!",
        "insertionIndex": 0
      }
    }
  ]
}
```

```HTTP
# Example: Merging data into a presentation
# This typically involves reading data from a source (e.g., a spreadsheet) and then using API calls to update or create slides with that data.
# Specific API calls would depend on the data structure and desired presentation output.
```

```HTTP
# Example: Adding a chart to a slide
# This requires defining the chart type, data, and properties, then using createSheetsChart or createImageChart.
# Example for creating a Sheets chart:
POST https://slides.googleapis.com/v1/presentations/{presentationId}:batchUpdate
Content-Type: application/json

{
  "requests": [
    {
      "createSheetsChart": {
        "objectId": "myChartId",
        "chart": {
          "spec": {
            "title": "Sample Chart",
            "sheetsChart": {
              "chartType": "COLUMN_CHART",
              "series": [
                {
                  "seriesInfo": {
                    "type": "SERIES",
                    "targetAxis": "LEFT_AXIS"
                  }
                }
              ],
              "categories": [
                {
                  "categoryInfo": {
                    "type": "SERIES"
                  }
                }
              ]
            }
          },
          "assets": {
            "linkedSheetId": "YOUR_SHEET_ID",
            "chartData": {
              "type": "SHEETS_CHART_DATA",
              "sheetsChartData": {
                "chartId": YOUR_SHEET_CHART_ID
              }
            }
          }
        },
        "elementProperties": {
          "pageId": "mySlideId",
          "size": {
            "height": {"magnitude": 300, "unit": "PT"},
            "width": {"magnitude": 400, "unit": "PT"}
          },
          "transform": {
            "scaleX": 1,
            "scaleY": 1,
            "translateX": 100,
            "translateY": 100,
            "unit": "PT"
          }
        }
      }
    }
  ]
}
```

```HTTP
# Example: Modifying and styling text
POST https://slides.googleapis.com/v1/presentations/{presentationId}:batchUpdate
Content-Type: application/json

{
  "requests": [
    {
      "updateTextStyle": {
        "objectId": "myTextId",
        "textRange": {
          "type": "ALL"
        },
        "style": {
          "foregroundColor": {
            "opaqueColor": {
              "rgbColor": {"red": 0.0, "green": 0.0, "blue": 1.0}
            }
          },
          "bold": true,
          "fontSize": {"magnitude": 24, "unit": "PT"}
        },
        "fields": "foregroundColor,bold,fontSize"
      }
    }
  ]
}
```

--------------------------------

### 'fields' Parameter Example: Selecting Top-Level Field

Source: https://developers.google.com/workspace/slides/api/guides/performance_hl=zh-cn

A straightforward example of using the 'fields' parameter to request a single top-level field ('title') from the resource.

```url
title
```

--------------------------------

### Objective-C Client Library

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=es-419

Instructions for obtaining and using the Google Slides API client library for Objective-C, including a link to the developer's guide.

```APIDOC
## Objective-C Client Library

### Description
Obtain the latest Google Slides API client library for Objective-C and refer to the client library developer's guide for integration.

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

### PHP Client Library

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=es-419

Instructions for obtaining and using the Google Slides API client library for PHP, including a link to the developer's guide.

```APIDOC
## PHP Client Library

### Description
Obtain the latest Google Slides API client library for PHP and refer to the client library developer's guide for integration.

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

### Presentations: get

Source: https://developers.google.com/workspace/slides/api/reference/rest_hl=bn

Gets the latest version of the specified presentation.

```APIDOC
## GET /v1/presentations/{presentationId}

### Description
Gets the latest version of the specified presentation.

### Method
GET

### Endpoint
`/v1/presentations/{presentationId}`

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to retrieve.

### Response
#### Success Response (200)
- **presentation** (object) - The presentation object.

#### Response Example
```json
{
  "presentation": {
    "presentationId": "yourPresentationId",
    "title": "My Presentation"
    // ... other presentation details
  }
}
```
```

--------------------------------

### Read Page Element IDs - Response Example

Source: https://developers.google.com/workspace/slides/api/samples/reading_hl=fr

An example JSON response for the `presentations.pages.get` request when fetching page element IDs. It returns a `Page` object containing an array of `pageElements`, each with its unique `objectId`.

```JSON
{
  "pageElements": [
    {
      "objectId": "ge63a4b4_1_5"
    },
    {
      "objectId": "ge63a4b4_1_6"
    },
    {
      "objectId": "ge63a4b4_1_7"
    },
    {
      "objectId": "ge63a4b4_1_8"
    }
  ]
}
```

--------------------------------

### Read Credentials and Configure Google Slides API Client in Go

Source: https://developers.google.com/workspace/slides/api/quickstart/go_hl=ru

This Go code snippet reads a 'credentials.json' file, parses it to obtain Google API configuration, and then creates an authenticated HTTP client. It handles potential errors during file reading and configuration parsing. The scopes are set to 'readonly' for presentations.

```go
b, err := os.ReadFile("credentials.json")
if err != nil {
	log.Fatalf("Unable to read client secret file: %v", err)
}

config, err := google.ConfigFromJSON(b, "https://www.googleapis.com/auth/presentations.readonly")
if err != nil {
	log.Fatalf("Unable to parse client secret file to config: %v", err)
}
client := getClient(config)
```

--------------------------------

### Java Authentication and Presentation Creation with Slides API

Source: https://developers.google.com/workspace/slides/api/quickstart/java

This Java code snippet demonstrates how to authenticate with the Google Workspace Slides API and create a new presentation. It requires the Google Client Library for Java and appropriate OAuth 2.0 credentials. The output is a newly created Google Slides presentation.

```java
import com.google.api.services.slides.v1.SlidesService;
import com.google.api.services.slides.v1.model.Presentation;
import java.io.IOException;
import java.util.Collections;

// ... inside a method or class ...

// Build the service object
// This assumes you have already set up authentication and obtained a credential object
// SlidesService service = new SlidesService.Builder(GoogleNetHttpTransport.HTTP_TRANSPORT, JacksonFactory.getDefaultInstance(), credential)
//     .setApplicationName("Google-Slides-Quickstart")
//     .build();

// Define the presentation title
// Presentation presentation = new Presentation()
//     .setPresentationTitle("New Presentation from Java Quickstart");

// Call the Slides API to create the presentation
// presentation = service.presentations().create(presentation).execute();

// System.out.println("Created presentation ID: " + presentation.getPresentationId());

```

--------------------------------

### Transform Operations - Arrow Example

Source: https://developers.google.com/workspace/slides/api/samples/transform_hl=vi

This section provides an example of an arrow shape with its size and transformation data, as it might be retrieved using the `presentations.pages.get` method. The example uses Measurement units like EMU and PT.

```APIDOC
## GET /v1/presentations/{presentationId}/pages/{pageId}/... (Conceptual Example)

### Description
Retrieves the details of a specific page element, including its size and transformation data.

### Method
GET

### Endpoint
`/v1/presentations/{presentationId}/pages/{pageId}/elements/{pageElementId}`

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation.
- **pageId** (string) - Required - The ID of the page containing the element.
- **pageElementId** (string) - Required - The ID of the page element to retrieve.

### Response
#### Success Response (200)
- **objectId** (string) - The unique ID of the page element.
- **size** (object) - The dimensions of the page element.
  - **width** (object) - The width of the element.
    - **magnitude** (number) - The magnitude of the width.
    - **unit** (string) - The unit of measurement for the width (e.g., 'EMU').
  - **height** (object) - The height of the element.
    - **magnitude** (number) - The magnitude of the height.
    - **unit** (string) - The unit of measurement for the height (e.g., 'EMU').
- **transform** (object) - The transformation applied to the page element.
  - **scaleX** (number) - The scaling factor along the X-axis.
  - **scaleY** (number) - The scaling factor along the Y-axis.
  - **shearX** (number) - The shear factor along the X-axis.
  - **shearY** (number) - The shear factor along the Y-axis.
  - **translateX** (number) - The translation distance along the X-axis.
  - **translateY** (number) - The translation distance along the Y-axis.
  - **unit** (string) - The unit of measurement for the transformation (e.g., 'EMU').
- **shape** (object) - Describes the shape of the element.
  - **shapeType** (string) - The type of shape (e.g., 'RIGHT_ARROW').

#### Response Example
```json
{
  "objectId": "PAGE_ELEMENT_ID",
  "size": {
    "width": {
      "magnitude": 3000000,
      "unit": "EMU"
    },
    "height": {
      "magnitude": 3000000,
      "unit": "EMU"
    }
  },
  "transform": {
    "scaleX": 0.3,
    "scaleY": 0.12,
    "shearX": 0,
    "shearY": 0,
    "translateX": 2000000,
    "translateY": 550000,
    "unit": "EMU"
  },
  "shape": {
    "shapeType": "RIGHT_ARROW"
  }
}
```
```

--------------------------------

### 'fields' Parameter Example: Selecting Top-Level Fields

Source: https://developers.google.com/workspace/slides/api/guides/performance_hl=zh-cn

Shows a basic usage of the 'fields' parameter to select specific top-level fields from a response. This example requests both the 'etag' field and the 'items' array.

```url
etag,items
```

--------------------------------

### Read Slide Object IDs - Response Example

Source: https://developers.google.com/workspace/slides/api/samples/reading_hl=fr

An example JSON response for the `presentations.get` request when fetching slide object IDs. It returns a `Presentation` object containing an array of slide objects, each with its unique `objectId`.

```JSON
{
  "slides": [
    {
      "objectId": "ge63a4b4_1_0"
    },
    {
      "objectId": "ge63a4b4_1_9"
    },
    {
      "objectId": "ge63a4b4_1_23"
    },
    {
      "objectId": "ge63a4b4_1_35"
    },
    {
      "objectId": "ge63a4b4_1_43"
    }
  ]
}
```

--------------------------------

### Authenticate and list presentations using Google Slides API in Go

Source: https://developers.google.com/workspace/slides/api/quickstart/go

This Go code snippet shows how to authenticate with Google Cloud and use the Slides API to list presentations. It requires the 'google.golang.org/api/slides/v1' package and handles OAuth 2.0 authentication flow. The output is a list of presentation titles.

```go
package main

import (
	"context"
	"log"

	"golang.org/x/oauth2"
	"google.golang.org/api/option"
	"google.golang.org/api/slides/v1"
)

func main() {
	ctx := context.Background()

	// Load client secrets from a file.
	// See https://developers.google.com/workspace/guides/create-credentials#service-account
	// for more information on creating service accounts.
	client, err := GetClient(ctx, slides.SlidesReadonlyScope)
	if err != nil {
		log.Fatalf("Unable to get Slides client: %v", err)
	}

	ssrv, err := slides.NewService(ctx, option.WithHTTPClient(client))
	if err != nil {
		log.Fatalf("Unable to create Slides Service: %v", err)
	}

	// Print the names and IDs of the next 10 presentations.
	resp, err := ssrv.Presentations.List().Context(ctx).Do()
	if err != nil {
		log.Fatalf("Unable to list presentations: %v", err)
	}

	if len(resp.Presentations) == 0 {
		fmt.Println("No presentations found.")
	} else {
		fmt.Println("Presentations:")
		for _, p := range resp.Presentations {
			fmt.Printf("%s (%s)\\n", p.Name, p.PresentationId)
		}
	}
}

// GetClient uses a helper to create a valid OAuth 2.0 client for this application.
func GetClient(ctx context.Context, scope string) (*http.Client, error) {
	// TODO: Use an actual OAuth 2.0 flow. For example, use:
	// b, err := ioutil.ReadFile("client_secret.json")
	// if err != nil, open and parse a client_secret.json file.

	config, err := google.ConfigFromJSON(ctx, b, scope)
	if err != nil {
		return nil, fmt.Errorf("unable to parse client secret file: %v", err)
	}

	authenticator := auth.NewAPIAuthenticator(ctx, config)
	return authenticator.Client()
}

```

--------------------------------

### Slides Codelab

Source: https://developers.google.com/workspace/slides/api/samples_hl=pt-br

A codelab that teaches how to use the Google Slides API as a custom presentation tool for analyzing common open-source software licenses from GitHub using BigQuery.

```APIDOC
## Google Slides API Codelab

### Description
This codelab guides you through using the Google Slides API to create custom presentations. It focuses on analyzing open-source software licenses by querying GitHub data via BigQuery and visualizing the results in Google Slides.

### Learning Objectives
*   Querying open-source data using BigQuery.
*   Creating slides programmatically with the Slides API.
*   Presenting data insights effectively using Google Slides.
```

--------------------------------

### Node.js Client Library

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=es-419

Instructions for obtaining and using the Google Slides API client library for Node.js, including a link to the developer's guide.

```APIDOC
## Node.js Client Library

### Description
Obtain the latest Google Slides API client library for Node.js and refer to the client library developer's guide for integration.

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

### Markdown to Slides Command-Line Tool

Source: https://developers.google.com/workspace/slides/api/samples_hl=de

Explore a command-line tool that generates presentations from Markdown files. This tool allows you to experiment with the Slides API or fork the repository to customize its output for your JavaScript applications.

```APIDOC
## Markdown to Slides Tool

### Description
A command-line tool designed to generate presentations directly from Markdown files. This tool serves as an excellent way to explore the capabilities of the Google Slides API. You can also fork the repository and modify the code to integrate Google Slides output into your own JavaScript applications.

### Usage
[Further details on how to use the tool would be provided here, including installation and command-line arguments.]

### Repository
[Link to the GitHub repository for forking and modification.]
```

--------------------------------

### Add Text to a Slide using Google Apps Script

Source: https://developers.google.com/workspace/slides/api/quickstart/apps-script

This example illustrates adding text to a specific shape on a Google Slides slide using Google Apps Script. It assumes a slide and a shape on that slide already exist. The function modifies the content of the specified shape.

```javascript
function addTextToShape() {
  var presentation = SlidesApp.getActivePresentation();
  var slide = presentation.getSlides()[0]; // Get the first slide
  var shapes = slide.getShapes();
  if (shapes.length > 0) {
    var shape = shapes[0]; // Assume the first shape
    var textRange = shape.getText();
    textRange.setText("This is added text.");
    Logger.log("Text added to shape.");
  } else {
    Logger.log("No shapes found on the slide.");
  }
}
```

--------------------------------

### Google Slides API - Samples and Recipes Overview

Source: https://developers.google.com/workspace/slides/api/samples_hl=bn

This section provides an overview of the available sample applications and recipes for the Google Slides API. These resources demonstrate how to perform various actions using the API, from basic reading and writing to complex operations like managing presentations and manipulating slides.

```APIDOC
## Google Slides API - Samples and Recipes

### Description
This section presents a set of sample applications and "recipes" that demonstrate how to translate a desired Google Slides API action into an intended Google Slide action. These examples are presented as HTTP requests to be language-neutral.

### Key Resources:
*   **Codelabs:** Learn how to use the Google Slides API as a custom presentation tool for analyzing common software licenses, querying GitHub data with BigQuery, and generating slide decks.
*   **Sample Applications:** Discover tools like the Markdown to Slides command-line tool for generating slide decks from markdown files. You can explore the Slides API or fork the repository to adapt the code for your JavaScript applications.
*   **Recipes:** Examples listed in this section showcase how to express common actions in Slides as Slides API requests. These cover various categories:
    *   **Basic Reading:** Recipes demonstrating common ways to read information from presentations.
    *   **Basic Writing:** Recipes showing common ways to write to presentations.
    *   **Element Operations:** Recipes demonstrating common element creation and editing tasks.
    *   **Presentation Operations:** Recipes showing how to create and manage presentations.
    *   **Slide Operations:** Recipes showing how to create, move, and delete slides within a presentation.
    *   **Table Operations:** Recipes showing how to create and edit tables within a slide.
    *   **Transform Operations:** Recipes showing how to resize and reposition elements within a slide.

### Best Practices:
*   **Batch Updates:** Use the `presentations.batchUpdate` method whenever possible to bundle multiple updates into a single method call. This reduces client HTTP overhead, minimizes the number of queries, decreases the number of re-reads in the presentation, and applies all changes atomically.
*   **Field Masks:** To further improve performance, use field masks when reading and updating presentations, pages, and page elements.
```

--------------------------------

### Markdown to Slides Command-Line Tool

Source: https://developers.google.com/workspace/slides/api/samples_hl=hi

This command-line tool enables the generation of slide decks from Markdown files. It serves as an example for learning the Slides API and can be forked to customize the output within JavaScript applications.

```bash
# Example usage (assuming the tool is installed and configured):
markdown-to-slides --input my-document.md --output my-presentation.pptx
```

```javascript
// Conceptual example of how the tool might use the Slides API (simplified)
const { google } = require('googleapis');
const slides = google.slides('v1');

async function generateSlides(markdownContent) {
  // Parse markdown content into presentation structure
  const presentation = parseMarkdown(markdownContent);

  // Authenticate with Google Slides API
  const auth = await getAuthenticatedClient();

  // Create a new presentation
  const newPresentation = await slides.presentations.create({
    auth,
    resource: {
      title: presentation.title
    }
  });
  const presentationId = newPresentation.data.presentationId;

  // Add slides and content using batchUpdate
  const requests = [];
  // ... logic to convert presentation structure to batchUpdate requests ...

  await slides.presentations.batchUpdate({
    auth,
    presentationId: presentationId,
    resource: { requests: requests }
  });

  console.log(`Presentation created with ID: ${presentationId}`);
}
```

--------------------------------

### JavaScript Client Library

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=es-419

Instructions for using the Google Slides API client library for JavaScript, with a link to the client library developer's guide.

```APIDOC
## JavaScript Client Library

### Description
Read the client library developer's guide for instructions on using the Google Slides API client library for JavaScript.

### Method
N/A (Library usage)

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

### Create Presentation

Source: https://developers.google.com/workspace/slides/api/samples/presentation_hl=pt-br

This section details how to create a new blank presentation file using the Google Slides API. It also mentions an alternative method using the Google Drive API.

```APIDOC
## POST /v1/presentations

### Description
Creates a blank presentation file with a specified title.

### Method
POST

### Endpoint
https://slides.googleapis.com/v1/presentations

### Parameters
#### Request Body
- **title** (string) - Required - The title for the new presentation.

### Request Example
```json
{
  "title": "My New Presentation"
}
```

### Response
#### Success Response (200)
- **presentationId** (string) - The ID of the newly created presentation.
- **presentation** (object) - The created presentation object.

#### Response Example
```json
{
  "presentationId": "abcdef12345",
  "presentation": {
    "title": "My New Presentation"
  }
}
```
```

--------------------------------

### GET /v1/presentations/{presentationId}

Source: https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations.pages/images

Gets a presentation by its ID.

```APIDOC
## GET /v1/presentations/{presentationId}

### Description
Gets a presentation by its ID.

### Method
GET

### Endpoint
/v1/presentations/{presentationId}

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to retrieve.

#### Query Parameters
None

#### Request Body
None

### Request Example
```json
{}
```

### Response
#### Success Response (200)
- **presentationId** (string) - The ID of the presentation.
- **notes** (string) - The notes of the presentation.
- **title** (string) - The title of the presentation.

#### Response Example
```json
{
  "presentationId": "12345",
  "notes": "This is a sample presentation.",
  "title": "Sample Presentation"
}
```
```

--------------------------------

### Slides Codelab

Source: https://developers.google.com/workspace/slides/api/samples_hl=de

Engage with the Slides Codelab to learn how to utilize the Google Slides API as a custom presentation tool for analyzing common software licenses.

```APIDOC
## Slides Codelab

### Description
This codelab provides a hands-on learning experience using the Google Slides API. You will learn how to build a custom presentation tool that analyzes the most common software licenses. The codelab guides you through querying open-source code on GitHub using BigQuery and then generating a presentation of your findings with the Slides API.

### Learning Objectives

*   Querying open-source code data with BigQuery.
*   Creating presentations programmatically using the Google Slides API.
*   Presenting analysis results effectively through automated slides.
```

--------------------------------

### Representing Text Elements in Google Slides API

Source: https://developers.google.com/workspace/slides/api/concepts/text_hl=zh-cn

This JSON snippet illustrates how text content within a shape or table cell is structured as a sequence of TextElement objects. Each element has start and end indices and contains either a paragraph marker or a text run with associated styles.

```json
{
  "textElements": [
    {
      "endIndex": 224,
      "paragraphMarker": { "style": {} }
    },
    {
      "endIndex": 130,
      "textRun": { "content": "Li lingues differe in li grammatica e li vocabules. Omnicos directe al desirabilite de un nov ", "style": {} }
    },
    {
      "endIndex": 143,
      "startIndex": 130,
      "textRun": { "content": "lingua franca", "style": { "italic": True } }
    },
    {
      "endIndex": 224,
      "startIndex": 143,
      "textRun": { "content": ": solmen va esser necessi far:\n", "style": {} }
    },
    {
      "endIndex": 243,
      "startIndex": 224,
      "paragraphMarker": {
        "style": { "indentStart": { "magnitude": 36, "unit": "PT" }, "direction": "LEFT_TO_RIGHT", "indentFirstLine": { "magnitude": 18, "unit": "PT" }, "spacingMode": "COLLAPSE_LISTS" },
        "bullet": { "listId": "foo123", "glyph": "\u25cf" }
      }
    },
    {
      "endIndex": 243,
      "startIndex": 224,
      "textRun": { "content": "uniform grammatica\n", "style": {} }
    },
    {
      "endIndex": 257,
      "startIndex": 243,
      "paragraphMarker": {
          "style": { "indentStart": { "magnitude": 36, "unit": "PT" }, "direction": "LEFT_TO_RIGHT", "indentFirstLine": { "magnitude": 18, "unit": "PT" }, "spacingMode": "COLLAPSE_LISTS" },
          "bullet": { "listId": "foo123", "glyph": "\u25cf" }
      }
    },
    {
      "endIndex": 257,
      "startIndex": 243,
      "textRun": { "content": "Pronunciation\n", "style": {} }
    },
    {
      "endIndex": 277,
      "startIndex": 257,
      "paragraphMarker": {
          "style": { "indentStart": { "magnitude": 36, "unit": "PT" }, "indentFirstLine": { "magnitude": 18, "unit": "PT" }, "spacingMode": "COLLAPSE_LISTS" },
          "bullet": { "listId": "foo123", "glyph": "\u25cf" }
      }
    },
    {
      "endIndex": 277,
      "startIndex": 257,
      "textRun": { "content": "plu sommun paroles.\n", "style": {} }
    },
    {
      "endIndex": 500,
      "startIndex": 277,
      "paragraphMarker": { "style": {} }
    },
    {
      "endIndex": 500,
      "startIndex": 277,
      "textRun": { "content": "Ka swu thefognay, tay waddeant varpa u inzo.\n", "style": {} }
    }
  ]
}
```

--------------------------------

### Arrow Shape Example

Source: https://developers.google.com/workspace/slides/api/samples/transform_hl=es-419

This example demonstrates the structure of an arrow shape element, including its size and transformation properties, as it might be retrieved via a `presentations.pages.get` request.

```APIDOC
## Arrow Shape Example

### Description
This section provides an example of an arrow shape `PageElement` with its associated size and transformation data. This data can typically be retrieved using the `presentations.pages.get` method. The example uses EMU (English Metric Unit) and pt (point) as measurement units.

### Example Page Element

```json
{
  "objectId": "PAGE_ELEMENT_ID",
  "size": {
    "width": {
      "magnitude": 3000000,
      "unit": "EMU"
    },
    "height": {
      "magnitude": 3000000,
      "unit": "EMU"
    }
  },
  "transform": {
    "scaleX": 0.3,
    "scaleY": 0.12,
    "shearX": 0,
    "shearY": 0,
    "translateX": 2000000,
    "translateY":  550000,
    "unit": "EMU"
  },
  "shape": {
    "shapeType": "RIGHT_ARROW"
  }
}
```
```

--------------------------------

### OAuth 2.0 Authorization Setup

Source: https://developers.google.com/workspace/slides/api/scopes_hl=fr

Configure the OAuth 2.0 consent screen and select scopes to define the information displayed to users and app reviewers. Register your app for later publication.

```APIDOC
## Configure OAuth 2.0 for Authorization

### Description
Set up the OAuth 2.0 consent screen, choose application settings, and register your application. This process ensures that users are informed about the data your application will access and allows for app review and publication.

### Method
N/A (Configuration Steps)

### Endpoint
N/A (Configuration Steps)

### Parameters
N/A (Configuration Steps)

### Request Example
N/A (Configuration Steps)

### Response
N/A (Configuration Steps)

## Slides API Scopes

### Description
Understand and select the appropriate scopes for the Google Slides API. Scopes define the level of access your application has to user data. Choose the minimum necessary scopes to ensure user privacy and security.

### Method
N/A (Scope Selection)

### Endpoint
N/A (Scope Selection)

### Parameters
#### Query Parameters
- **scope** (string) - Required - The OAuth 2.0 scope representing the permissions requested by the application. Examples include `https://www.googleapis.com/auth/presentations.readonly` for read-only access to presentations.

### Request Example
N/A (Scope Selection Example)

### Response
N/A (Scope Selection Example)
```

--------------------------------

### Google Slides API Recipes

Source: https://developers.google.com/workspace/slides/api/samples_hl=hi

Examples demonstrating how common actions in Slides are represented as Slides API requests. These recipes are shown as HTTP requests for language independence and cover various operations.

```APIDOC
## Google Slides API Recipes

### Description
This section provides examples that show how common actions in Slides are represented as Slides API requests. These examples are shown as HTTP requests so that they can be used in any language. Refer to the guides here to learn how to implement the Slides API request protocol in a specific language using the Google API Client Libraries.

### Method
HTTP requests (language-agnostic)

### Endpoint
Slides API endpoints (specific endpoints vary by recipe)

### Parameters
N/A (Examples provided as HTTP requests)

### Request Example
```http
POST /v1/presentations HTTP/1.1
Host: slides.googleapis.com
Content-Type: application/json

{
  "title": "My New Presentation"
}
```

### Response
#### Success Response (200)
Details of the created or modified presentation.

#### Response Example
```json
{
  "presentationId": "12345abcde",
  "title": "My New Presentation"
}
```

### Recipe Categories
- Basic reading
- General writing
- Element-related actions
- Presentation-related actions
- Slide-related actions
- Table-related actions
- Transform operations
```

--------------------------------

### Update Shape Properties with Field Mask (POST)

Source: https://developers.google.com/workspace/slides/api/guides/field-masks_hl=zh-cn

This example shows how to use a field mask within a `presentations.batchUpdate` request to update specific fields of a shape. The `fields` mask in the `updateShapeProperties` request indicates that only the `shapeBackgroundFill.solidFill.color` should be changed to `DARK1`, and the `outline` should be unset. Fields not specified in the mask are left unchanged.

```http
POST https://slides.googleapis.com/v1/presentations/presentationId:batchUpdate
```

--------------------------------

### Create Presentation

Source: https://developers.google.com/workspace/slides/api/samples/presentation_hl=fr

This section shows how to create a new, empty presentation file using the Google Slides API. It also mentions an alternative method using the Google Drive API.

```APIDOC
## POST /v1/presentations

### Description
Creates a new, empty presentation file with a specified title.

### Method
POST

### Endpoint
https://slides.googleapis.com/v1/presentations

### Request Body
- **title** (string) - Required - The title for the new presentation.

### Request Example
```json
{
  "title": "My New Presentation"
}
```

### Response
#### Success Response (200)
- **presentationId** (string) - The ID of the newly created presentation.
- **presentationName** (string) - The title of the newly created presentation.

#### Response Example
```json
{
  "presentationId": "presentation_id_123",
  "presentationName": "My New Presentation"
}
```
```

--------------------------------

### Create Presentation

Source: https://developers.google.com/workspace/slides/api/samples/presentation_hl=zh-cn

This example demonstrates how to create a new blank presentation file using the `presentations.create` method.

```APIDOC
## POST /v1/presentations

### Description
Creates a new blank presentation file.

### Method
POST

### Endpoint
https://slides.googleapis.com/v1/presentations

### Parameters
#### Request Body
- **title** (string) - Required - The title of the new presentation.

### Request Example
```json
{
  "title": "My New Presentation"
}
```

### Response
#### Success Response (200)
- **presentationId** (string) - The ID of the newly created presentation.
- **presentation** (object) - The created presentation object.
  - **title** (string) - The title of the presentation.
  - **slides** (array) - A list of slides in the presentation.
  - **slideProperties** (object) - Properties of the slides.

#### Response Example
```json
{
  "presentationId": "PRESENTATION_ID",
  "presentation": {
    "title": "My New Presentation",
    "slides": [],
    "slideProperties": {}
  }
}
```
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

### GET /v1/presentations/{presentationId}

Source: https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations/get

The get method retrieves a presentation. It returns the presentation object, including all slides, pages, and their contents.

```APIDOC
## GET /v1/presentations/{presentationId}

### Description
Retrieves a presentation. It returns the presentation object, including all slides, pages, and their contents.

### Method
GET

### Endpoint
/v1/presentations/{presentationId}

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to retrieve.

### Response
#### Success Response (200)
- **presentationId** (string) - The ID of the presentation.
- **title** (string) - The title of the presentation.
- **slides** (array of objects) - A list of slides in the presentation.

#### Response Example
```json
{
  "presentationId": "abcdef12345",
  "title": "My Presentation",
  "slides": [
    {
      "pageId": "slide1_id",
      "pageType": "SLIDE",
      "slideProperties": {
        "pageNumber": 1
      }
    }
  ]
}
```
```

--------------------------------

### Create a Presentation using Node.js - Google Slides API

Source: https://developers.google.com/workspace/slides/api/quickstart/nodejs

This snippet demonstrates how to create a new Google Slides presentation using the Google Slides API with Node.js. It requires authentication and sets up a basic presentation. Ensure you have the necessary Google Cloud credentials and Node.js environment set up.

```javascript
const {google} = require('googleapis');

async function createPresentation(auth) {
  const slides = google.slides({version: 'v1', auth});
  const presentation = {
    title: 'My New Presentation',
  };
  try {
    const response = await slides.presentations.create({ presentation });
    console.log(`Created presentation with ID: ${response.data.presentationId}`);
    return response.data.presentationId;
  } catch (err) {
    console.error('The API returned an error:', err);
    return null;
  }
}

// Example usage (assuming 'auth' is an authenticated OAuth2 client)
// const auth = ...;
// createPresentation(auth);

```

--------------------------------

### Merge Image into Google Slides Presentation (Apps Script)

Source: https://developers.google.com/workspace/slides/api/guides/merge

This Apps Script snippet shows how to replace shapes with images in a Google Slides presentation. It utilizes the `replaceAllShapesWithImage` request to insert an image, automatically fitting it within the bounds of a specified shape while maintaining aspect ratio. This example requires prior setup of the Slides service and presentation ID.

```javascript
function replaceImage() {
  const presentationId = 'YOUR_PRESENTATION_ID';
  const presentation = SlidesApp.openById(presentationId);

  // Replace '{{company-logo}}' with a company logo image
  presentation.replaceAllShapesWithImage('{{company-logo}}', 'https://www.example.com/images/company-logo.png');

  // Replace '{{customer-graphic}}' with a customer graphic image
  presentation.replaceAllShapesWithImage('{{customer-graphic}}', 'https://www.example.com/images/customer-graphic.jpg');
}
```

--------------------------------

### Update TextStyle Request

Source: https://developers.google.com/workspace/slides/api/concepts/text_hl=hi

Example of an UpdateTextStyleRequest to modify the foreground color of text within a placeholder. It demonstrates the use of a field mask to target specific style properties.

```APIDOC
## POST /v1/presentations/{presentationId}:batchUpdate

### Description
This endpoint allows you to update the text style of elements within a Google Slides presentation. This example specifically shows how to update the foreground color of text in a placeholder.

### Method
POST

### Endpoint
`/v1/presentations/{presentationId}:batchUpdate`

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to update.

#### Request Body
- **requests** (array) - Required - A list of requests to perform.
  - **updateTextStyle** (object) - Required - Request to update the text style.
    - **objectId** (string) - Required - The object ID of the shape or placeholder to update.
    - **style** (object) - Required - The text style to apply.
      - **foregroundColor** (object) - Optional - The color of the text.
        - **opaqueColor** (object) - Optional - An opaque color.
          - **themeColor** (string) - Optional - A theme color.
    - **textRange** (object) - Required - The range of text to update.
      - **type** (string) - Required - The type of text range (e.g., "ALL").
    - **fields** (string) - Required - A comma-separated list of fields to update.

### Request Example
```json
{
  "requests": [
    {
      "updateTextStyle": {
        "objectId": "ChildPlaceholder",
        "style": {
          "foregroundColor": {
            "opaqueColor": {
              "themeColor": "DARK1"
            }
          }
        },
        "textRange": {
          "type": "ALL"
        },
        "fields": "foregroundColor"
      }
    }
  ]
}
```

### Response
#### Success Response (200 OK)
- **presentationId** (string) - The ID of the presentation.
- **replies** (array) - A list of replies corresponding to the requests.

#### Response Example
```json
{
  "presentationId": "YOUR_PRESENTATION_ID",
  "replies": [
    {
      "updateTextStyle": {
        "objectId": "ChildPlaceholder"
      }
    }
  ]
}
```
```

--------------------------------

### Pages: get

Source: https://developers.google.com/workspace/slides/api/reference/rest_hl=bn

Gets the latest version of the specified page in the presentation.

```APIDOC
## GET /v1/presentations/{presentationId}/pages/{pageObjectId}

### Description
Gets the latest version of the specified page in the presentation.

### Method
GET

### Endpoint
`/v1/presentations/{presentationId}/pages/{pageObjectId}`

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation.
- **pageObjectId** (string) - Required - The object ID of the page to retrieve.

### Response
#### Success Response (200)
- **page** (object) - The page object.

#### Response Example
```json
{
  "page": {
    "objectId": "yourPageObjectId",
    "pageType": "SLIDE",
    "slideProperties": {
      // ... slide properties
    }
  }
}
```
```

--------------------------------

### List Slides and Elements in Google Slides API (Go)

Source: https://developers.google.com/workspace/slides/api/quickstart/go

This Go code snippet iterates through all slides in a Google Slides presentation and prints the number of page elements on each slide. It requires the `google-api-go-client` library and the presentation ID as input. The output is a formatted string indicating the slide number and its element count.

```go
presentation, err := service.Presentations.Get(presentationId).Do()
if err != nil {
    log.Fatalf("Unable to get presentation. %v", err)
}

fmt.Printf("Presentation '%s' contains:
", presentation.PresentationId)
for i, slide := range presentation.Slides {
    fmt.Printf("- Slide #%d contains %d elements.\n", (i + 1),
        len(slide.PageElements))
}
```

--------------------------------

### Google Slides API - Sample Applications

Source: https://developers.google.com/workspace/slides/api/samples_hl=pl

Discover practical tools built with the Google Slides API, such as a command-line tool for generating presentations from Markdown files.

```APIDOC
## Markdown to Slides CLI

### Description
The Markdown to Slides command-line tool allows you to generate presentations from Markdown files. You can use this tool to explore the Slides API or fork the repository and modify the code to serve Google Slides output in a JavaScript application.

### Method
Command-line execution

### Endpoint
N/A

### Parameters
- `markdown_file` (string) - Required - Path to the Markdown file.
- `output_file` (string) - Optional - Path for the generated presentation file.

### Request Example
```bash
markdown-to-slides --input my-presentation.md --output presentation.pptx
```

### Response
N/A (Generates a presentation file)

### Notes
This sample application provides a practical way to convert Markdown content into Google Slides presentations.
```

--------------------------------

### Update TextStyle Request Example

Source: https://developers.google.com/workspace/slides/api/concepts/text

This example demonstrates how to use an UpdateTextStyleRequest to modify the text style of a shape, specifically setting the foreground color.

```APIDOC
## POST /v1/presentations/{presentationId}:batchUpdate

### Description
This endpoint allows you to update various aspects of a presentation, including text styles. The example below shows how to update the foreground color of text within a specific shape.

### Method
POST

### Endpoint
`/v1/presentations/{presentationId}:batchUpdate`

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to update.

#### Request Body
- **requests** (array) - Required - A list of requests to be executed.
  - **updateTextStyle** (object) - Required - A request to update the text style.
    - **objectId** (string) - Required - The object ID of the shape to update.
    - **style** (object) - Required - The text style to apply.
      - **foregroundColor** (object) - The foreground color of the text.
        - **opaqueColor** (object) - The opaque color.
          - **themeColor** (string) - Required - The theme color to use (e.g., "DARK1").
    - **textRange** (object) - The range of text to style.
      - **type** (string) - Required - The type of text range (e.g., "ALL").
    - **fields** (string) - Required - A comma-separated list of fields to update (e.g., "foregroundColor").

### Request Example
```json
{
  "requests": [
    {
      "updateTextStyle": {
        "objectId": "ChildPlaceholder",
        "style": {
          "foregroundColor": {
            "opaqueColor": {
              "themeColor": "DARK1"
            }
          }
        },
        "textRange": {
          "type": "ALL"
        },
        "fields": "foregroundColor"
      }
    }
  ]
}
```

### Response
#### Success Response (200)
- **presentationId** (string) - The ID of the presentation.
- **replies** (array) - A list of replies corresponding to the requests.

#### Response Example
```json
{
  "presentationId": "YOUR_PRESENTATION_ID",
  "replies": [
    {
      "updateTextStyle": {
        "objectId": "ChildPlaceholder"
      }
    }
  ]
}
```
```

--------------------------------

### Initialize Google Slides API in Java

Source: https://developers.google.com/workspace/slides/api/quickstart/java

This snippet demonstrates the necessary import statements and class definition for initializing the Google Slides API in a Java application. It includes dependencies for authentication, HTTP communication, JSON handling, and the Slides API models. It also sets the application name.

```java
import com.google.api.client.googleapis.auth.oauth2.GoogleClientSecrets;
import com.google.api.client.googleapis.javanet.GoogleNetHttpTransport;
import com.google.api.client.http.javanet.NetHttpTransport;
import com.google.api.client.json.JsonFactory;
import com.google.api.client.json.gson.GsonFactory;
import com.google.api.client.util.store.FileDataStoreFactory;
import com.google.api.services.slides.v1.Slides;
import com.google.api.services.slides.v1.SlidesScopes;
import com.google.api.services.slides.v1.model.Page;
import com.google.api.services.slides.v1.model.Presentation;
import java.io.FileNotFoundException;
import java.io.IOException;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.security.GeneralSecurityException;
import java.util.Collections;
import java.util.List;

public class SlidesQuickstart {
  private static final String APPLICATION_NAME = "Google Slides API Java Quickstart";

```

--------------------------------

### POST /v1/presentations/{PRESENTATION_ID}:batchUpdate

Source: https://developers.google.com/workspace/slides/api/samples/transform_hl=ru

This endpoint allows you to perform batch updates on a presentation, including moving page elements. The example demonstrates moving an element using both absolute and relative transformations.

```APIDOC
## POST /v1/presentations/{PRESENTATION_ID}:batchUpdate

### Description
This endpoint allows you to perform batch updates on a presentation. The `updatePageElementTransform` request can be used to move elements on a slide using absolute or relative positioning.

### Method
POST

### Endpoint
`https://slides.googleapis.com/v1/presentations/{PRESENTATION_ID}:batchUpdate`

### Parameters
#### Path Parameters
- **PRESENTATION_ID** (string) - Required - The ID of the presentation to update.

#### Query Parameters
None

#### Request Body
- **requests** (array) - Required - A list of requests to be executed.
  - **updatePageElementTransform** (object) - Required - Updates the transform of a page element.
    - **objectId** (string) - Required - The object ID of the page element to update.
    - **applyMode** (string) - Required - The mode to apply the transform. Can be `ABSOLUTE` or `RELATIVE`.
    - **transform** (object) - Required - The transform to apply to the page element.
      - **scaleX** (number) - Optional - The scale factor along the X-axis.
      - **scaleY** (number) - Optional - The scale factor along the Y-axis.
      - **translateX** (number) - Optional - The translation distance along the X-axis in EMU.
      - **translateY** (number) - Optional - The translation distance along the Y-axis in EMU.
      - **unit** (string) - Optional - The unit of the translation. Typically `EMU`.

### Request Example
```json
{
  "requests": [
    {
      "updatePageElementTransform": {
        "objectId": "PAGE_ELEMENT_ID",
        "applyMode": "ABSOLUTE",
        "transform": {
          "scaleX": 0.3,
          "scaleY": 0.12,
          "translateX": 2000000,
          "translateY": 150000,
          "unit": "EMU"
        }
      }
    },
    {
      "updatePageElementTransform": {
        "objectId": "PAGE_ELEMENT_ID",
        "applyMode": "RELATIVE",
        "transform": {
          "scaleX": 1,
          "scaleY": 1,
          "translateX": 40000,
          "translateY": -35000,
          "unit": "EMU"
        }
      }
    }
  ]
}
```

### Response
#### Success Response (200)
- **updateResults** (array) - A list of results for each request in the batch update.

#### Response Example
```json
{
  "updateResults": [
    {},
    {}
  ]
}
```
```

--------------------------------

### JavaScript Slides API Interaction Example

Source: https://developers.google.com/workspace/slides/api/quickstart/javascript_hl=es

This JavaScript code snippet is part of a larger example that interacts with the Google Slides API. It demonstrates how to retrieve the number of elements on a slide and format the output string. It relies on the Google API client library.

```javascript
              const numElements = slide.pageElements.length;
              return `${str}- Slide #${index} contains ${numElements} elements\n`;
            },
            'Slides:\n');
        document.getElementById('content').innerText = output;
      }
    </script>
    <script async defer src="https://apis.google.com/js/api.js" onload="gapiLoaded()"></script>
    <script async defer src="https://accounts.google.com/gsi/client" onload="gisLoaded()"></script>
  </body>
</html>
```

--------------------------------

### Exchange Authorization Code for Token (Go)

Source: https://developers.google.com/workspace/slides/api/quickstart/go_hl=ru

This function exchanges an authorization code for an OAuth2 token. It uses the `oauth2` package and requires a configuration object and the authorization code. If an error occurs during the exchange, it logs a fatal error and exits. Otherwise, it returns the obtained token.

```go
func (config *oauth2.Config) Exchange(ctx context.Context, authCode string) (*Token, error) {
	// ... implementation details ...
	log.Fatalf("Unable to retrieve token from web: %v", err)
	return tok
}
```

--------------------------------

### Arrow Shape Transformation Example

Source: https://developers.google.com/workspace/slides/api/samples/transform_hl=fr

This example demonstrates the data structure for an arrow shape, including its size and transformation properties, as it might be retrieved from a `presentations.pages.get` request.

```APIDOC
## GET /v1/presentations/{presentationId}/pages/{pageObjectId}

### Description
Retrieves the details of a specific page element, including its size and transformation properties.

### Method
GET

### Endpoint
`/v1/presentations/{presentationId}/pages/{pageObjectId}`

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation.
- **pageObjectId** (string) - Required - The ID of the page.

### Request Example
```
GET https://slides.googleapis.com/v1/presentations/PRESENTATION_ID/pages/PAGE_ID
```

### Response
#### Success Response (200)
- **objectId** (string) - The unique ID of the page element.
- **size** (object) - The dimensions of the page element.
  - **width** (object) - The width of the element.
    - **magnitude** (number) - The magnitude of the width.
    - **unit** (string) - The unit of measurement (e.g., 'EMU', 'PT').
  - **height** (object) - The height of the element.
    - **magnitude** (number) - The magnitude of the height.
    - **unit** (string) - The unit of measurement (e.g., 'EMU', 'PT').
- **transform** (object) - The transformation applied to the element.
  - **scaleX** (number) - The scale factor along the X-axis.
  - **scaleY** (number) - The scale factor along the Y-axis.
  - **shearX** (number) - The shear factor along the X-axis.
  - **shearY** (number) - The shear factor along the Y-axis.
  - **translateX** (number) - The translation distance along the X-axis.
  - **translateY** (number) - The translation distance along the Y-axis.
  - **unit** (string) - The unit of measurement for transformations (e.g., 'EMU').
- **shape** (object) - Defines the shape properties.
  - **shapeType** (string) - The type of shape (e.g., 'RIGHT_ARROW').

#### Response Example
```json
{
  "objectId": "PAGE_ELEMENT_ID",
  "size": {
    "width": {
      "magnitude": 3000000,
      "unit": "EMU"
    },
    "height": {
      "magnitude": 3000000,
      "unit": "EMU"
    }
  },
  "transform": {
    "scaleX": 0.3,
    "scaleY": 0.12,
    "shearX": 0,
    "shearY": 0,
    "translateX": 2000000,
    "translateY": 550000,
    "unit": "EMU"
  },
  "shape": {
    "shapeType": "RIGHT_ARROW"
  }
}
```
```

--------------------------------

### Create a blank presentation

Source: https://developers.google.com/workspace/slides/api/guides/presentations

This example demonstrates how to create a blank presentation with a specified title using the `create` method on the presentations collection.

```APIDOC
## POST /v1/presentations

### Description
Creates a blank presentation with a specified title.

### Method
POST

### Endpoint
/v1/presentations

### Parameters
#### Request Body
- **title** (string) - Required - The title of the presentation.

### Request Example
```json
{
  "title": "My New Presentation"
}
```

### Response
#### Success Response (200)
- **presentationId** (string) - The ID of the newly created presentation.

#### Response Example
```json
{
  "presentationId": "12345abcde"
}
```
```

--------------------------------

### Create a Google Apps Script Project

Source: https://developers.google.com/workspace/slides/api/quickstart/apps-script

This snippet shows how to create a new Google Apps Script project. This is the first step to interact with Google Workspace services programmatically. No external dependencies are required as it's part of the Google Apps Script environment.

```javascript
function createSlidesApp() {
  var presentation = SlidesApp.create("My new presentation");
  Logger.log("Created presentation: %s", presentation.getId());
}
```

--------------------------------

### Arrow Shape Example

Source: https://developers.google.com/workspace/slides/api/samples/transform_hl=zh-cn

This section provides an example of an arrow shape's size and transformation data, which can be retrieved using the presentations.pages.get method.

```APIDOC
## Arrow Shape Example

This section provides an example of an arrow shape's size and transformation data.

### Request

```json
{
  "objectId": "PAGE_ELEMENT_ID",
  "size": {
    "width": {
      "magnitude": 3000000,
      "unit": "EMU"
    },
    "height": {
      "magnitude": 3000000,
      "unit": "EMU"
    }
  },
  "transform": {
    "scaleX": 0.3,
    "scaleY": 0.12,
    "shearX": 0,
    "shearY": 0,
    "translateX": 2000000,
    "translateY":  550000,
    "unit": "EMU"
  },
  "shape": {
    "shapeType": "RIGHT_ARROW"
  }
}
```
```

--------------------------------

### Markdown to Slides Command-Line Tool

Source: https://developers.google.com/workspace/slides/api/samples_hl=hi

Generate slide decks from Markdown files using this command-line tool. It serves as an example for learning the Slides API and can be forked to integrate Slides output into your JavaScript applications.

```APIDOC
## Markdown to Slides Command-Line Tool

### Description
This command-line tool allows you to generate slide decks from Markdown files. It can be used to learn about the Slides API, and you can fork the repository to modify the code to display Slides output in your own JavaScript application.

### Method
N/A (Command-line tool)

### Endpoint
N/A (Command-line tool)

### Parameters
N/A

### Request Example
N/A

### Response
N/A
```

--------------------------------

### Create Presentation

Source: https://developers.google.com/workspace/slides/api/samples/presentation_hl=zh-tw

Example of how to create a new, blank presentation file with a specified title using the `presentations.create` method.

```APIDOC
## Create Presentation

### Description
This endpoint creates a new blank presentation file with a given title.

### Method
POST

### Endpoint
https://slides.googleapis.com/v1/presentations

### Request Body
- **title** (string) - Required - The title for the new presentation.

### Request Example
```json
{
  "title": "My New Presentation"
}
```

### Response
#### Success Response (200)
- **presentationId** (string) - The ID of the newly created presentation.
- **title** (string) - The title of the newly created presentation.

#### Response Example
```json
{
  "presentationId": "PRESENTATION_ID",
  "title": "My New Presentation"
}
```
```

--------------------------------

### Google Slides API Client Libraries Overview

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=zh-tw

The Google Slides API is built on HTTP and JSON, allowing standard HTTP clients to interact with it. Client libraries offer better language integration, security, and support for authorized calls.

```APIDOC
## Overview

### Description

The Google Slides API uses HTTP and JSON, making it accessible via standard HTTP clients. Google API client libraries enhance this by providing language integration, improved security, and simplified authorization.

### Supported Languages

- Go
- Java
- JavaScript
- .NET
- Node.js
- Objective-C
- PHP
- Python
- Ruby
```

--------------------------------

### Update Text Content and Style in Slides API

Source: https://developers.google.com/workspace/slides/api/concepts/text

This example shows how to update the content and style of a text run within a Google Slides presentation using the Slides API. It specifies the start and end indices of the text to be modified, along with the new content and an empty style object. This is applicable for scenarios where text content or its basic styling needs to be programmatically adjusted.

```json
{
  "endIndex": 243,
  "startIndex": 224,
  "textRun": {
    "content": "uniform grammatica\n",
    "style": {}
  }
}
```

--------------------------------

### Google Slides API Recipes

Source: https://developers.google.com/workspace/slides/api/samples_hl=fr

A collection of recipes demonstrating how to express common actions in Slides as Google Slides API requests. These examples are presented as HTTP requests for language neutrality.

```APIDOC
## Google Slides API Recipes Overview

### Description
This section provides a categorized list of 'recipes' that translate common actions within Google Slides into specific Google Slides API requests, presented as HTTP requests.

### Method
N/A (Recipe category description)

### Endpoint
N/A (Recipe category description)

### Parameters
N/A

### Request Example
N/A

### Response
N/A

### Recipe Categories:
*   **Basic Reading**: Common methods for reading presentation information.
*   **Basic Writing**: Common methods for writing to a presentation.
*   **Element Operations**: Creating and modifying page elements.
*   **Presentation Operations**: Creating and manipulating presentations.
*   **Slide Operations**: Creating, moving, and deleting slides.
*   **Table Operations**: Creating and modifying tables on a slide.
*   **Transformation Operations**: Modifying the size and position of slide elements.

### Further Information
[https://developers.google.com/slides/api/samples/recipes](https://developers.google.com/slides/api/samples/recipes)
```

--------------------------------

### Retrieve Token from File (Go)

Source: https://developers.google.com/workspace/slides/api/quickstart/go_hl=ru

This function attempts to retrieve an OAuth2 token from a specified local file. It opens the file and returns the token and any error encountered. If the file cannot be opened, it returns `nil` for the token and the error.

```go
func tokenFromFile(file string) (*oauth2.Token, error) {
	f, err := os.Open(file)
	if err != nil {
		return nil, err
	}
defer f.Close()
	// ... token unmarshalling logic ...
}
```

--------------------------------

### UpdateTextStyleRequest Example

Source: https://developers.google.com/workspace/slides/api/concepts/text_hl=id

An example of how to send an UpdateTextStyleRequest to modify text styles within a presentation, specifically focusing on foreground color.

```APIDOC
## POST /v1/presentations/{presentationId}:batchUpdate

### Description
Updates the text style of a range of text in a presentation. This example demonstrates changing the foreground color of text within a placeholder.

### Method
POST

### Endpoint
/v1/presentations/{presentationId}:batchUpdate

### Request Body
- **requests** (array) - Required - A list of requests to apply to the presentation. This example includes an `UpdateTextStyleRequest`.
  - **updateTextStyle** (object) - Contains details for updating text style.
    - **objectId** (string) - Required - The object ID of the shape or table cell containing the text to update.
    - **style** (object) - Required - The style to apply to the text. This example sets `foregroundColor`.
      - **foregroundColor** (object) - Defines the color of the text.
        - **opaqueColor** (object) - Represents a solid color.
          - **themeColor** (string) - Required - The theme color to use (e.g., `DARK1`, `LIGHT1`, `DARK2`, `LIGHT2`, `ACCENT1` to `ACCENT6`, `TEXT_1`, `BACKGROUND1`, `TEXT_2`, `BACKGROUND2`).
    - **textRange** (object) - Required - The range of text to update.
      - **type** (string) - The type of text range. `ALL` applies to the entire text content.
    - **fields** (string) - Required - A comma-separated list of fields to update. This example uses `foregroundColor`.
```

--------------------------------

### Create Presentation with Apps Script

Source: https://developers.google.com/workspace/slides/api/quickstart/apps-script

This Apps Script function demonstrates how to create a new Google Slides presentation using the Slides API. It requires the 'slides.presentations.create' scope and returns a presentation object.

```JavaScript
function createPresentation() {
  const presentation = SlidesApp.create("My New Presentation");
  Logger.log("Created presentation: %s", presentation.getId());
  return presentation;
}
```

--------------------------------

### Google Slides API Recipes Overview

Source: https://developers.google.com/workspace/slides/api/samples_hl=pt-br

Recipes demonstrate common actions in Google Slides expressed as Slides API requests. They are categorized into Basic Reading, Basic Writing, Element Operations, Presentation Operations, Slide Operations, Table Operations, and Transformation Operations.

```APIDOC
## Google Slides API Recipes

### Description
Recipes demonstrate how to express common actions in Google Slides as Slides API requests. These examples are presented as HTTP requests to be language-neutral.

### Categories
*   **Basic Reading:** Recipes showing common ways to read information from a presentation.
*   **Basic Writing:** Recipes showing common ways to write to a presentation.
*   **Element Operations:** Recipes showing common creation and editing tasks for page elements.
*   **Presentation Operations:** Recipes showing how to create and manipulate a presentation.
*   **Slide Operations:** Recipes showing how to create, move, and delete slides in a presentation.
*   **Table Operations:** Recipes showing how to create and edit tables on a slide.
*   **Transformation Operations:** Recipes showing how to resize and reposition elements on a slide.

### Best Practices
*   Use the `presentations.batchUpdate` method to group multiple update requests into a single method call for efficiency and atomicity.
*   Utilize field masks when reading and updating presentations, pages, and page elements to improve performance.
```

--------------------------------

### Agregar biblioteca cliente de Java (Gradle) a build.gradle

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=es-419

Instala la biblioteca cliente de la API de Google Slides para Java en tu proyecto Gradle agregando la dependencia especificada a tu archivo build.gradle.

```gradle
compile 'com.google.apis:google-api-services-slides:v1-rev20220715'
```

--------------------------------

### Slides Text Merging (Go)

Source: https://developers.google.com/workspace/slides/api/guides/merge

Example snippet demonstrating how to merge text into a Google Slides presentation using the Go client library. This specific example retrieves data from Google Sheets and prepares it for insertion into a slide.

```APIDOC
## GET /v1/presentations/{presentationId}/slides/{slideId}:replaceAllText

### Description
This endpoint, or a related function in the client library, is used to replace text within a presentation. The Go example demonstrates fetching data that could be used in such a replacement operation.

### Method
Potentially a POST or PUT request to a method that handles text replacement, often abstracted by the client library.

### Endpoint
`slides.googleapis.com/v1/presentations/{presentationId}/slides/{slideId}:replaceAllText` (Illustrative, actual client library usage may differ)

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation.
- **slideId** (string) - Required - The ID of the slide within the presentation.

#### Query Parameters
None explicitly shown in the provided snippet.

#### Request Body
(Not directly shown, but would contain replacement information)
- **requests** (array) - Required - A list of `ReplaceTextRequest` objects.
  - **replaceText** (string) - Required - The text to find and replace.
  - **withText** (string) - Required - The text to replace with.

### Request Example
```json
{
  "requests": [
    {
      "replaceAllText": {
        "containsText": {
          "text": "{{CUSTOMER_NAME}}"
        },
        "replaceText": "Acme Corporation"
      }
    }
  ]
}
```

### Response
#### Success Response (200)
- **presentationId** (string) - The ID of the presentation.
- **replies** (array) - A list of replies to the requests.

#### Response Example
```json
{
  "presentationId": "your-presentation-id",
  "replies": [
    {
      "replaceAllText": {
        "objectIds": ["1234567890"]
      }
    }
  ]
}
```
```

--------------------------------

### Basic Data Combination Recipe

Source: https://developers.google.com/workspace/slides/api/guides/merge_hl=es

A step-by-step guide on how to prepare a presentation template and use the Slides API to combine data.

```APIDOC
## Basic Data Combination Recipe

This section outlines the fundamental steps to combine data into a Google Slides presentation using a template.

1.  **Create a Template Presentation**: Design your presentation in Google Slides with placeholder content to establish the layout.
2.  **Insert Labels**: Replace placeholder content with unique labels (e.g., `{{account-holder-name}}`). These labels are text strings within text boxes or shapes.
3.  **Copy the Presentation**: Use the Google Drive API to create a copy of your template presentation.
4.  **Replace Content with API**: Utilize the `batchUpdate` method of the Slides API. Use `replaceAllText` requests to substitute text labels with actual data and `replaceAllShapesWithImage` to replace shapes with images.
```

--------------------------------

### Google Slides API Support

Source: https://developers.google.com/workspace/slides/api/guides/performance

Information and resources for getting support for the Google Slides API.

```APIDOC
## Support

Information and resources for getting support for the Google Slides API.

### Endpoint

N/A (Support landing page)

### Parameters

N/A

### Request Example

N/A

### Response

N/A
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

### Slides API Text Style Update Setup (PHP)

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=es-419

Initializes the Google Client and Slides service for PHP. This snippet sets up the necessary components to interact with the Google Slides API, including authentication and service instantiation. It is a prerequisite for making API calls like updating text styles.

```php
<?php

use Google\Client;
use Google\Service\Drive;
use Google\Service\Slides;
use Google\Service\Slides\Request;

```

--------------------------------

### OAuth 2.0 Credentials Setup

Source: https://developers.google.com/workspace/slides/api/quickstart/nodejs_hl=vi

Steps to create OAuth 2.0 client IDs in the Google Cloud Console for desktop applications.

```APIDOC
## OAuth 2.0 Credentials Setup

### Description
Steps to create OAuth 2.0 client IDs in the Google Cloud Console for desktop applications to authenticate users and access their data.

### Steps
1. Navigate to the Google Cloud Console: Menu > **Google Auth platform** > **Apps**.
2. Click **Create app**.
3. Select **App type** > **Desktop app**.
4. Enter a name for the credentials in the **Name** field. This name is only visible in the Google Cloud Console.
5. Click **Create**.
6. Save the downloaded JSON file as `credentials.json` and place it in your project's working directory.
```

--------------------------------

### Gradle을 사용하여 Java용 Google Slides API 클라이언트 라이브러리 추가

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=ko

Java 프로젝트에 Google Slides API 클라이언트 라이브러리를 추가하기 위한 Gradle 종속성을 구성합니다. Maven Central 저장소에서 사용 가능한 버전을 확인할 수 있습니다.

```gradle
compile 'com.google.apis:google-api-services-slides:v1-rev-API-YEAR'
```

--------------------------------

### Add Image to Slide using Slides API

Source: https://developers.google.com/workspace/slides/api/samples/writing

Shows how to add an image to a slide using the `presentations.batchUpdate` method with the `createImage` request. It requires an image URL, page ID, and allows for scaling and positioning using `elementProperties`. The example specifies dimensions in 'PT' units.

```scdoc
{
  "requests": [
    {
      "createImage": {
        "url": <var translate="no">IMAGE_URL</var>,
        "elementProperties": {
          "pageObjectId":  <var translate="no">PAGE_ID</var>,
          "size": {
            "width": {
              "magnitude": 30,
              "unit": "PT"
            },
            "height": {
              "magnitude": 30,
              "unit": "PT"
            }
          },
          "transform": {
            "scaleX": 1,
            "scaleY": 1,
            "translateX": 200,
            "translateY": 100,
            "unit": "PT"
          }
        }
      }
    }
  ]
}
```

--------------------------------

### Retrieve OAuth Token from Local File (Go)

Source: https://developers.google.com/workspace/slides/api/quickstart/go

This Go function reads an OAuth 2.0 token from a local file. It opens the specified file, handles potential file opening errors, and defers closing the file. It then initializes an empty token and returns it along with any potential errors encountered during file operations.

```Go
f, err := os.Open(file)
if err != nil {
	return nil, err
}
defer f.Close()
tok := &oauth2.Token{}
```

--------------------------------

### Load OAuth Token from JSON file

Source: https://developers.google.com/workspace/slides/api/quickstart/go

This function loads an OAuth token from a specified JSON file path. It uses the `encoding/json` package to decode the token from the file. Ensure the file exists and is a valid JSON representation of an oauth2.Token.

```go
func tokenFromFile(file string) (*oauth2.Token, error) {
	f, err := os.Open(file)
	if err != nil {
		return nil, err
	}
defer f.Close()
	ok := &oauth2.Token{}
	err = json.NewDecoder(f).Decode(tok)
	return tok, err
}
```

--------------------------------

### Create Presentation using Go

Source: https://developers.google.com/workspace/slides/api/guides/presentations_hl=th

สร้างงานนำเสนอเปล่าโดยใช้ Go SDK สำหรับ Google Slides API ตัวอย่างนี้จะสร้างอ็อบเจกต์งานนำเสนอ กำหนดชื่อเรื่อง และใช้บริการ Slides เพื่อสร้างงานนำเสนอโดยระบุฟิลด์ 'presentationId'

```go
// Create a presentation and request a PresentationId.
p := &slides.Presentation{
	Title: "Title",
}
presentation, err := slidesService.Presentations.Create(p).Fields(
	"presentationId",
).Do()
if err != nil {
	log.Fatalf("Unable to create presentation. %v", err)
}
fmt.Printf("Created presentation with ID: %s", presentation.PresentationId)
```

--------------------------------

### Add Charts to a Slide using Google Slides API

Source: https://developers.google.com/workspace/slides/api/samples_hl=de

Provides an example of how to add charts to a slide in a Google Slides presentation using the Slides API. This includes specifying the chart type, data source, and visual properties of the chart.

```HTTP
POST https://slides.googleapis.com/v1/presentations/PRESENTATION_ID:batchUpdate
{
  "requests": [
    {
      "createSheetsChart": {
        "objectId": "YOUR_CHART_OBJECT_ID",
        "chart": {
          "spec": {
            "title": "Sample Chart",
            "chartType": "COLUMN_CHART",
            "sheetsChartData": {
              "spreadsheetId": "YOUR_SPREADSHEET_ID",
              "sheetId": "YOUR_SHEET_ID",
              "range": "A1:B5"
            }
          },
          "position": {
            "center": {
              "magnitude": 300,
              "unit": "PT"
            },
            "size": {
              "height": {
                "magnitude": 200,
                "unit": "PT"
              },
              "width": {
                "magnitude": 400,
                "unit": "PT"
              }
            }
          }
        },
        "elementProperties": {
          "pageObjectId": "YOUR_SLIDE_OBJECT_ID"
        }
      }
    }
  ]
}
```

--------------------------------

### Move Element Using Slides API (batchUpdate)

Source: https://developers.google.com/workspace/slides/api/samples/transform_hl=ru

Demonstrates how to move a page element using the `presentations.batchUpdate` method. It includes examples for both absolute and relative positioning, specifying the element's ID, apply mode, and transformation matrix. The transformations use the EMU unit.

```json
{
  "requests": [
    {
      "updatePageElementTransform": {
        "objectId": "PAGE_ELEMENT_ID",
        "applyMode": "ABSOLUTE",
        "transform": {
            "scaleX": 0.3,
            "scaleY": 0.12,
            "translateX": 2000000,
            "translateY":  150000,
            "unit": "EMU"
        }
      }
    },
    {
      "updatePageElementTransform": {
        "objectId": "PAGE_ELEMENT_ID",
        "applyMode": "RELATIVE",
        "transform": {
            "scaleX": 1,
            "scaleY": 1,
            "translateX":  40000,
            "translateY": -35000
        }
      }
    }
  ]
}
```

--------------------------------

### Initialize Drive API Client in Java

Source: https://developers.google.com/workspace/slides/api/guides/merge

This example demonstrates the creation of a Drive API client. Similar to the Slides API client, it uses NetHttpTransport and GsonFactory for building the service. An HttpRequestInitializer, which handles authentication, is a necessary dependency. The application name is also specified.

```java
HttpRequestInitializer requestInitializer = new HttpCredentialsAdapter(credentials);
Drive driveService = new Drive.Builder(new NetHttpTransport(),
        GsonFactory.getDefaultInstance(),
        requestInitializer)
        .setApplicationName("Slides samples")
        .build();
```

--------------------------------

### Add a Text Box to a Slide

Source: https://developers.google.com/workspace/slides/api/samples/writing_hl=es-419

This example shows how to add a new text box with specified text, size, and position to a slide using the `CreateShapeRequest` and `insertText` methods within a `batchUpdate` call.

```APIDOC
## POST /v1/presentations/{PRESENTATION_ID}:batchUpdate

### Description
Adds a new text box to a specified slide.

### Method
POST

### Endpoint
`https://slides.googleapis.com/v1/presentations/PRESENTATION_ID:batchUpdate`

### Parameters
#### Path Parameters
- **PRESENTATION_ID** (string) - Required - The ID of the presentation.
- **PAGE_ID** (string) - Required - The ID of the page where the text box will be added.
- **PAGE_ELEMENT_ID** (string) - Required - The ID to assign to the new text box object.

#### Query Parameters
None

#### Request Body
- **requests** (array) - Required - An array of requests to perform in a batch update.
  - **createShape** (object) - Defines the properties of the shape to be created.
    - **objectId** (string) - Required - The ID of the object for the shape.
    - **shapeType** (string) - Required - Set to `"TEXT_BOX"`.
    - **elementProperties** (object) - The properties of the shape's element.
      - **pageObjectId** (string) - Required - The ID of the page where the element will be created.
      - **size** (object) - The size of the element.
        - **width** (object) - Required - The width of the element.
          - **magnitude** (number) - Required - The magnitude of the width.
          - **unit** (string) - Required - The unit of measurement (e.g., `"PT"`).
        - **height** (object) - Required - The height of the element.
          - **magnitude** (number) - Required - The magnitude of the height.
          - **unit** (string) - Required - The unit of measurement (e.g., `"PT"`).
      - **transform** (object) - The transform of the element.
        - **scaleX** (number) - Required - The X scale factor.
        - **scaleY** (number) - Required - The Y scale factor.
        - **translateX** (number) - Required - The X translation.
        - **translateY** (number) - Required - The Y translation.
        - **unit** (string) - Required - The unit of measurement (e.g., `"PT"`).
  - **insertText** (object) - Defines the text to insert into the shape.
    - **objectId** (string) - Required - The ID of the object to insert text into.
    - **text** (string) - Required - The text to insert.
    - **insertionIndex** (integer) - Required - The index at which to insert the text.

### Request Example
```json
{
  "requests": [
    {
      "createShape": {
        "objectId": "PAGE_ELEMENT_ID",
        "shapeType": "TEXT_BOX",
        "elementProperties": {
          "pageObjectId":  "PAGE_ID",
          "size": {
            "width": {
              "magnitude": 150,
              "unit": "PT"
            },
            "height": {
              "magnitude": 50,
              "unit": "PT"
            }
          },
          "transform": {
            "scaleX": 1,
            "scaleY": 1,
            "translateX": 200,
            "translateY": 100,
            "unit": "PT"
          }
        }
      }
    },
    {
      "insertText": {
        "objectId": "PAGE_ELEMENT_ID",
        "text": "My Added Text Box",
        "insertionIndex": 0
      }
    }
  ]
}
```

### Response
#### Success Response (200)
An empty response body indicates success for batchUpdate operations.

#### Response Example
(No content)
```

--------------------------------

### Maven을 사용하여 Java용 Google Slides API 클라이언트 라이브러리 추가

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=ko

Java 프로젝트에 Google Slides API 클라이언트 라이브러리를 추가하기 위한 Maven 종속성을 구성합니다. Maven Central 저장소에서 사용 가능한 버전을 확인할 수 있습니다.

```xml
<dependency>
    <groupId>com.google.apis</groupId>
    <artifactId>google-api-services-slides</artifactId>
    <version>v1-rev-API-YEAR</version>
</dependency>
```

--------------------------------

### Affine Transform Reference

Source: https://developers.google.com/workspace/slides/api/samples/writing

Details the structure for applying transformations to page elements, such as scaling and translation.

```APIDOC
## Affine Transform Structure

### Description
Defines the affine transformation applied to a page element.

### Parameters
#### Request Body (Implicit)
- **transform** (object) - Optional - The affine transformation.
  - **scaleX** (number) - Optional - The X-axis scale factor.
  - **scaleY** (number) - Optional - The Y-axis scale factor.
  - **translateX** (number) - Optional - The X-axis translation value.
  - **translateY** (number) - Optional - The Y-axis translation value.
  - **unit** (string) - Optional - The unit of the translation values (e.g., "PT").

### Request Example
```json
{
  "transform": {
    "scaleX": 1,
    "scaleY": 1,
    "translateX": 4800000,
    "translateY": 450000,
    "unit": "PT"
  }
}
```

### Response
#### Success Response (200)
- **transform** (object) - The affine transformation.
  - **scaleX** (number) - The X-axis scale factor.
  - **scaleY** (number) - The Y-axis scale factor.
  - **translateX** (number) - The X-axis translation value.
  - **translateY** (number) - The Y-axis translation value.
  - **unit** (string) - The unit of the translation values.

#### Response Example
```json
{
  "transform": {
    "scaleX": 1,
    "scaleY": 1,
    "translateX": 4800000,
    "translateY": 450000,
    "unit": "PT"
  }
}
```
```

--------------------------------

### Replace Text in Shape - Java

Source: https://developers.google.com/workspace/slides/api/guides/styling_hl=ru

This Java code snippet shows how to replace text within a shape in a Google Slides presentation using the Slides API. It is part of a larger example demonstrating text replacement. This specific snippet likely forms part of a method that constructs and executes a `BatchUpdatePresentationRequest`. It requires the Google Slides API client library for Java and proper authentication setup.

```Java
import com.google.api.client.googleapis.json.GoogleJsonError;
import com.google.api.client.googleapis.json.GoogleJsonResponseException;
import com.google.api.client.http.HttpRequestInitializer;
import com.google.api.client.http.javanet.NetHttpTransport;
import com.google.api.client.json.gson.GsonFactory;

```

--------------------------------

### Authenticate and Create a Presentation with Node.js

Source: https://developers.google.com/workspace/slides/api/quickstart/nodejs

This snippet demonstrates how to authenticate with the Google Slides API using OAuth 2.0 and create a new presentation. It requires the 'googleapis' library and a service account key file.

```javascript
const { google } = require('googleapis');
const slides = google.slides('v1');
const KEYFILEPATH = 'path/to/your/service-account-key.json'; // Replace with your key file path
const SCOPES = ['https://www.googleapis.com/auth/presentations'];

async function createPresentation() {
  try {
    const auth = new google.auth.GoogleAuth({
      keyFile: KEYFILEPATH,
      scopes: SCOPES,
    });
    const client = await auth.getClient();
    google.options({ auth: client });

    const presentation = {
      title: 'My New Presentation',
    };

    const request = {
      resource: {
        title: presentation.title,
      },
    };

    const response = await slides.presentations.create(request);
    console.log(`Created presentation with ID: ${response.data.presentationId}`);
    return response.data;
  } catch (err) {
    console.error('Error creating presentation:', err);
    throw err;
  }
}

createPresentation();
```

--------------------------------

### Add Text to Slide using Slides API

Source: https://developers.google.com/workspace/slides/api/samples/writing

Demonstrates how to insert text into a slide using the `presentations.batchUpdate` method with `insertText` request. This requires a `PAGE_ELEMENT_ID` for insertion and the text content. The example shows the request payload structure.

```scdoc
{
  "requests": [
    {
      "insertText": {
        "objectId": <var translate="no">PAGE_ELEMENT_ID</var>,
        "text": "My Added Text Box",
        "insertionIndex": 0
      }
    }
  ]
}
```

--------------------------------

### Build Authorized Slides API Client (Java)

Source: https://developers.google.com/workspace/slides/api/quickstart/java

This snippet shows how to construct an authorized Slides API client service using Google Net HTTP transport, JSON factory, and user credentials. It requires the Google Client Library for Java and sets the application name for the API requests.

```java
final NetHttpTransport HTTP_TRANSPORT = GoogleNetHttpTransport.newTrustedTransport();
Slides service =
    new Slides.Builder(HTTP_TRANSPORT, JSON_FACTORY, getCredentials(HTTP_TRANSPORT))
        .setApplicationName(APPLICATION_NAME)
        .build();
```

--------------------------------

### GET /v1/presentations/{presentationId}

Source: https://developers.google.com/workspace/slides/api/guides/libraries

Retrieves a presentation from Google Slides. This endpoint allows you to get the details and content of a specific presentation.

```APIDOC
## GET /v1/presentations/{presentationId}

### Description
Retrieves a presentation from Google Slides. This endpoint allows you to get the details and content of a specific presentation.

### Method
GET

### Endpoint
/v1/presentations/{presentationId}

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to retrieve.

#### Query Parameters
None

#### Request Body
None

### Request Example
```
GET /v1/presentations/YOUR_PRESENTATION_ID
```

### Response
#### Success Response (200)
- **presentationId** (string) - The ID of the presentation.
- **presentation** (object) - The presentation object containing slides, page structure, etc.

#### Response Example
```json
{
  "presentationId": "YOUR_PRESENTATION_ID",
  "presentation": {
    "title": "Existing Presentation"
    // ... other presentation details
  }
}
```
```

--------------------------------

### List Presentations

Source: https://developers.google.com/workspace/slides/api/samples/presentation_hl=zh-tw

Example of how to list all presentation files in Google Drive using the Drive API's `files.list` method.

```APIDOC
## List Presentations

### Description
This endpoint lists all presentation files stored in Google Drive. Note that the Slides API itself does not provide this functionality; it is achieved using the Drive API.

### Method
GET

### Endpoint
https://www.googleapis.com/drive/v3/files

### Query Parameters
- **q** (string) - Required - A query string to filter files, specifically looking for "mimeType=application/vnd.google-apps.presentation".
- **fields** (string) - Required - Specifies the fields to return for each file, including 'id', 'name', and 'webViewLink'.

### Request Example
```
GET https://www.googleapis.com/drive/v3/files?q="mimeType=application/vnd.google-apps.presentation"&fields=files(id,name,webViewLink)
```

### Response
#### Success Response (200)
- **files** (array) - A list of presentation files.
  - **id** (string) - The unique ID of the file.
  - **name** (string) - The name of the file.
  - **webViewLink** (string) - A link to open the file in Google Slides.

#### Response Example
```json
{
  "files": [
    {
     "id": "abcdefghijklmnopqrstuvwxyz0123456789",
     "name": "Project Vision",
     "webViewLink": "https://docs.google.com/a/google.com/presentation/d/abcdefghijklmnopqrstuvwxyz0123456789/edit?usp=drivesdk"
    },
    {
     "id": "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789",
     "name": "Untitled Presentation",
     "webViewLink": "https://docs.google.com/a/google.com/presentation/d/ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789/edit?usp=drivesdk"
    }
  ]
}
```
```

--------------------------------

### Add Google Slides API Client Library to Maven Project

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=de

This code snippet shows how to add the Google Slides API client library dependency to your Maven project's `pom.xml` file. Ensure you check Maven Central for the latest available versions.

```xml
<dependency>
    <groupId>com.google.apis</groupId>
    <artifactId>google-api-services-slides</artifactId>
    <version>v1-rev20220710</version>
</dependency>
```

--------------------------------

### get

Source: https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations_hl=fr

Retrieves a presentation.

```APIDOC
## GET /{presentationId}

### Description
Récupère une présentation.

### Method
GET

### Endpoint
/{presentationId}

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to retrieve.

### Response
#### Success Response (200)
- **presentation** (Presentation) - The requested presentation object.

#### Response Example
```json
{
  "presentation": {
    // ... full presentation object ...
  }
}
```
```

--------------------------------

### GET Request for presentations.get in JavaScript

Source: https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations/get_hl=es-419

Ejemplo de cómo realizar una solicitud GET a la API de Google Slides para obtener una presentación específica usando JavaScript (Node.js). Requiere la biblioteca cliente de Google API y autenticación OAuth.

```javascript
const { google } = require('googleapis');

const SCOPES = ['https://www.googleapis.com/auth/presentations.readonly'];
const SERVICE_ACCOUNT_FILE = 'path/to/your/credentials.json'; // Ruta a tu archivo de credenciales

async function getPresentation(presentationId) {
  try {
    const auth = new google.auth.GoogleAuth({
      keyFile: SERVICE_ACCOUNT_FILE,
      scopes: SCOPES,
    });
    const authClient = await auth.getClient();
    const slides = google.slides({ version: 'v1', auth: authClient });

    const presentation = await slides.presentations.get({
      presentationId: presentationId,
    });
    console.log('Presentation retrieved successfully:');
    // Aquí puedes procesar los datos de la presentación
    console.log(presentation.data);
    return presentation.data;
  } catch (err) {
    console.error('The API returned an error:', err);
    return null;
  }
}

// Ejemplo de uso:
const presentationId = 'YOUR_PRESENTATION_ID'; // Reemplazar con el ID de tu presentación
getPresentation(presentationId);

```

--------------------------------

### Authenticate and List Slides in Node.js

Source: https://developers.google.com/workspace/slides/api/quickstart/nodejs_hl=ru

This Node.js code snippet authenticates with the Google Slides API using provided credentials and scopes, then creates a client to fetch presentation data. It requires the 'googleapis' library and a 'credentials.json' file.

```javascript
import { google } from 'googleapis';

// The scope for reading presentations.
const SCOPES = ['https://www.googleapis.com/auth/presentations.readonly'];
// The path to the credentials file.
const CREDENTIALS_PATH = path.join(process.cwd(), 'credentials.json');

/**
 * Prints the number of slides and elements in a sample presentation.
 * @see https://docs.google.com/presentation/d/1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc/edit
 */
async function listSlides() {
  // Authenticate with Google and get an authorized client.
  const auth = await authenticate({
    scopes: SCOPES,
    keyfilePath: CREDENTIALS_PATH,
  });

  // Create a new Slides API client.
  const slidesApi = google.slides({ version: 'v1', auth });
  // Get the presentation data.

```

--------------------------------

### Add Shapes and Text to a Slide using Google Slides API

Source: https://developers.google.com/workspace/slides/api/samples_hl=de

Shows how to add shapes and text boxes to a slide in a Google Slides presentation via the Slides API. This example covers defining the properties of the shape and the text content, including its styling and position on the slide.

```HTTP
POST https://slides.googleapis.com/v1/presentations/PRESENTATION_ID:batchUpdate
{
  "requests": [
    {
      "createShape": {
        "objectId": "YOUR_SHAPE_OBJECT_ID",
        "shapeType": "TEXT_BOX",
        "elementProperties": {
          "pageObjectId": "YOUR_SLIDE_OBJECT_ID",
          "size": {
            "height": {
              "magnitude": 100,
              "unit": "PT"
            },
            "width": {
              "magnitude": 200,
              "unit": "PT"
            }
          },
          "transform": {
            "scaleX": 1,
            "scaleY": 1,
            "translateX": 100,
            "translateY": 100,
            "unit": "PT"
          }
        }
      }
    },
    {
      "insertText": {
        "objectId": "YOUR_SHAPE_OBJECT_ID",
        "text": "Hello, Slides API!",
        "insertionIndex": 0
      }
    }
  ]
}
```

--------------------------------

### Add Google Slides API Client Library to Gradle Project

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=de

This code snippet demonstrates how to include the Google Slides API client library in your Gradle project's `build.gradle` file. You can find all available versions in the Maven Central Repository.

```gradle
implementation 'com.google.apis:google-api-services-slides:v1-rev20220710'
```

--------------------------------

### GET /presentations/{presentationId}/pages/{pageObjectId}

Source: https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations.pages/get_hl=tr

Retrieves the latest version of the specified page in a presentation.

```APIDOC
## GET /presentations/{presentationId}/pages/{pageObjectId}

### Description
Retrieves the latest version of the specified page in a presentation.

### Method
GET

### Endpoint
`https://slides.googleapis.com/v1/presentations/{presentationId}/pages/{pageObjectId}`

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to retrieve.
- **pageObjectId** (string) - Required - The object ID of the page to retrieve.

#### Request Body

This endpoint does not accept a request body.

### Request Example

No request body is applicable for this GET request.

### Response
#### Success Response (200)
- **Page** (object) - A `Page` object containing the details of the presentation page.

#### Response Example
```json
{
  "objectId": "string",
  "pageType": "string",
  "slideProperties": {
    "pageNumber": 0,
    "title": "string",
    "layoutProperties": {
      "colorScheme": {
        "primaryScheme": {
          "foregroundColor": {
            "alpha": 0.0,
            "red": 0.0,
            "green": 0.0,
            "blue": 0.0
          },
          "backgroundColor": {
            "alpha": 0.0,
            "red": 0.0,
            "green": 0.0,
            "blue": 0.0
          }
        },
        "secondaryScheme": {
          "foregroundColor": {
            "alpha": 0.0,
            "red": 0.0,
            "green": 0.0,
            "blue": 0.0
          },
          "backgroundColor": {
            "alpha": 0.0,
            "red": 0.0,
            "green": 0.0,
            "blue": 0.0
          }
        }
      }
    }
  },
  "layouts": [
    {
      "objectId": "string",
      "layoutProperties": {
        "name": "string",
        "displayName": "string",
        "colorScheme": {
          "primaryScheme": {
            "foregroundColor": {
              "alpha": 0.0,
              "red": 0.0,
              "green": 0.0,
              "blue": 0.0
            },
            "backgroundColor": {
              "alpha": 0.0,
              "red": 0.0,
              "green": 0.0,
              "blue": 0.0
            }
          },
          "secondaryScheme": {
            "foregroundColor": {
              "alpha": 0.0,
              "red": 0.0,
              "green": 0.0,
              "blue": 0.0
            },
            "backgroundColor": {
              "alpha": 0.0,
              "red": 0.0,
              "green": 0.0,
              "blue": 0.0
            }
          }
        }
      }
    }
  ]
}
```

### Authorization Scopes
Requires one of the following OAuth scopes:
- `https://www.googleapis.com/auth/drive`
- `https://www.googleapis.com/auth/drive.file`
- `https://www.googleapis.com/auth/drive.readonly`
- `https://www.googleapis.com/auth/presentations`
- `https://www.googleapis.com/auth/presentations.readonly`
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

### Create Image API

Source: https://developers.google.com/workspace/slides/api/guides/add-image_hl=zh-tw

This section details how to create an image on a slide using the Slides API. It covers the necessary parameters and provides examples for different client libraries.

```APIDOC
## POST /v1/presentations/{presentationId}:batchUpdate

### Description
Adds an image to a slide in a presentation.

### Method
POST

### Endpoint
/v1/presentations/{presentationId}:batchUpdate

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation.

#### Query Parameters
None

#### Request Body
- **requests** (array) - Required - An array of requests to perform.
  - **createImage** (object) - Required - Defines the properties for creating a new image.
    - **objectId** (string) - Required - The ID to use for the new image.
    - **url** (string) - Required - The URL of the image to add.
    - **elementProperties** (object) - Required - Properties of the element.
      - **pageObjectId** (string) - Required - The ID of the page to add the image to.
      - **size** (object) - Optional - The size of the image.
        - **height** (object) - Required - The height of the image.
          - **magnitude** (number) - Required - The magnitude of the size.
          - **unit** (string) - Required - The unit of the size (e.g., "EMU").
        - **width** (object) - Required - The width of the image.
          - **magnitude** (number) - Required - The magnitude of the size.
          - **unit** (string) - Required - The unit of the size (e.g., "EMU").
      - **transform** (object) - Optional - The transform of the image.
        - **scaleX** (number) - Required - The X scale factor.
        - **scaleY** (number) - Required - The Y scale factor.
        - **translateX** (number) - Required - The X translation.
        - **translateY** (number) - Required - The Y translation.
        - **unit** (string) - Required - The unit of the transform (e.g., "EMU").

### Request Example
```json
{
  "requests": [
    {
      "createImage": {
        "objectId": "MyImageId_01",
        "url": "https://www.google.com/images/branding/googlelogo/2x/googlelogo_color_272x92dp.png",
        "elementProperties": {
          "pageObjectId": "slideId",
          "size": {
            "height": {
              "magnitude": 4000000.0,
              "unit": "EMU"
            },
            "width": {
              "magnitude": 4000000.0,
              "unit": "EMU"
            }
          },
          "transform": {
            "scaleX": 1.0,
            "scaleY": 1.0,
            "translateX": 100000.0,
            "translateY": 100000.0,
            "unit": "EMU"
          }
        }
      }
    }
  ]
}
```

### Response
#### Success Response (200)
- **replies** (array) - Contains the replies to the requests.
  - **createImage** (object) - Response from the createImage request.
    - **objectId** (string) - The ID of the created image.
```

--------------------------------

### Arrow Shape Example

Source: https://developers.google.com/workspace/slides/api/samples/transform_hl=zh-tw

This section provides an example of an arrow shape's size and transformation data. The measurements are in EMU (English Metric Units) and pt (points).

```APIDOC
## Arrow Shape Example

This example assumes a sample arrow shape page element exists with the following size and transform data:

```json
{
  "objectId": "PAGE_ELEMENT_ID",
  "size": {
    "width": {
      "magnitude": 3000000,
      "unit": "EMU"
    },
    "height": {
      "magnitude": 3000000,
      "unit": "EMU"
    }
  },
  "transform": {
    "scaleX": 0.3,
    "scaleY": 0.12,
    "shearX": 0,
    "shearY": 0,
    "translateX": 2000000,
    "translateY":  550000,
    "unit": "EMU"
  },
  "shape": {
    "shapeType": "RIGHT_ARROW"
  }
}
```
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

### Arrow Shape Example Data

Source: https://developers.google.com/workspace/slides/api/samples/transform_hl=pt-br

This section provides example JSON data for an arrow shape element, illustrating its size and transformation properties as retrievable via a `presentations.pages.get` request.

```APIDOC
## Arrow Shape Example

### Description
This example shows the structure of a `PageElement` representing a right arrow shape, including its dimensions and transformation matrix. This data can be obtained using the `presentations.pages.get` method.

### Response Example (PageElement)
```json
{
  "objectId": "PAGE_ELEMENT_ID",
  "size": {
    "width": {
      "magnitude": 3000000,
      "unit": "EMU"
    },
    "height": {
      "magnitude": 3000000,
      "unit": "EMU"
    }
  },
  "transform": {
    "scaleX": 0.3,
    "scaleY": 0.12,
    "shearX": 0,
    "shearY": 0,
    "translateX": 2000000,
    "translateY": 550000,
    "unit": "EMU"
  },
  "shape": {
    "shapeType": "RIGHT_ARROW"
  }
}
```

### Notes
- The `objectId` should be replaced with the actual ID of the page element.
- Measurements use `EMU` and `pt` (points).
```

--------------------------------

### Google Slides API Samples

Source: https://developers.google.com/workspace/slides/api/guides/performance

Code samples demonstrating how to use the Google Slides API for various tasks.

```APIDOC
## Samples

Code samples demonstrating how to use the Google Slides API for various tasks.

### Endpoint

N/A (Samples landing page)

### Parameters

N/A

### Request Example

N/A

### Response

N/A
```

--------------------------------

### Adicionar biblioteca cliente Java (Maven) ao projeto

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=pt-br

Instrução Maven para adicionar a biblioteca de cliente da API do Google para Java ao seu projeto. Verifique o Repositório Central Maven para todas as versões disponíveis.

```xml
<dependency>
  <groupId>com.google.apis</groupId>
  <artifactId>google-api-services-slides</artifactId>
  <version>v1-rev20231002-2.0.0</version>
</dependency>
```

--------------------------------

### GET /v1/presentations/{presentationId}/pages/{pageObjectId}

Source: https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations.pages/get_hl=zh-cn

Retrieves the latest version of a specific page within a presentation.

```APIDOC
## GET /v1/presentations/{presentationId}/pages/{pageObjectId}

### Description
Retrieves the latest version of a specific page within a presentation.

### Method
GET

### Endpoint
`https://slides.googleapis.com/v1/presentations/{presentationId}/pages/{pageObjectId}`

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to retrieve.
- **pageObjectId** (string) - Required - The object ID of the page to retrieve.

#### Query Parameters
None

#### Request Body
Request body must be empty.

### Request Example
None (GET request)

### Response
#### Success Response (200)
- **Page** (object) - Contains the details of the requested page.

#### Response Example
```json
{
  "objectId": "1234567890",
  "pageType": "Presentation",
  "slideProperties": {
    "size": {
      "width": {"magnitude": 12800000, "unit": "EMU"},
      "height": {"magnitude": 7200000, "unit": "EMU"}
    },
    "placeholderIds": [
      "title",
      "body"
    ]
  },
  "வித்துs": []
}
```

### Authorization Scopes
Requires one of the following OAuth scopes:
- `https://www.googleapis.com/auth/drive`
- `https://www.googleapis.com/auth/drive.file`
- `https://www.googleapis.com/auth/drive.readonly`
- `https://www.googleapis.com/auth/presentations`
- `https://www.googleapis.com/auth/presentations.readonly`
```

--------------------------------

### Text Element Structure after TextStyle Update

Source: https://developers.google.com/workspace/slides/api/concepts/text_hl=hi

This example illustrates the structure of text elements within a slide after applying a text style update. It highlights how different text runs and paragraph markers are represented, including the content and applied styles like foreground color and bullet formatting.

```json
{
  "text": {
    "textElements": [
      {
        "startIndex": 0,
        "endIndex": 1,
        "paragraphMarker": {
          "style": {}
        }
      },
      {
        "startIndex": 0,
        "endIndex": 1,
        "textRun": {
          "content": "This is my first paragraph\n",
          "style": {}
        }
      },
      {
        "startIndex": 1,
        "endIndex": 2,
        "paragraphMarker": {
          "style": {},
          "bullet": {"nestingLevel": 1, "listId": "someListId", "glyph": "●" }
        }
      },
      {
        "startIndex": 1,
        "endIndex": 2,
        "textRun": {
          "content": "This paragraph is in a list\n",
          "style": {"foregroundColor": {"opaqueColor": {"themeColor": "DARK1"} }, },
          ...
        }
      }
    ]
  }
}
```

--------------------------------

### POST /v1/presentations/{PRESENTATION_ID}:batchUpdate (Create Slide)

Source: https://developers.google.com/workspace/slides/api/samples/slides

This example demonstrates how to create a new slide and insert it into a presentation at a specific index, using a predefined layout.

```APIDOC
## POST /v1/presentations/{PRESENTATION_ID}:batchUpdate

### Description
Creates a new slide in the presentation at a specified insertion index and uses a predefined layout. The `objectId` for the slide can be provided or generated by the API.

### Method
POST

### Endpoint
`https://slides.googleapis.com/v1/presentations/{PRESENTATION_ID}:batchUpdate`

### Parameters
#### Path Parameters
- **PRESENTATION_ID** (string) - Required - The ID of the presentation to update.

#### Request Body
- **requests** (array) - Required - A list of requests to be executed.
  - **createSlide** (object) - Required - Defines the properties of the slide to be created.
    - **objectId** (string) - Optional - The ID to assign to the slide. If omitted, the API generates one.
    - **insertionIndex** (integer) - Required - The zero-based index where the slide should be inserted.
    - **slideLayoutReference** (object) - Required - Specifies the layout for the new slide.
      - **predefinedLayout** (string) - Required - The name of the predefined layout to use (e.g., `TITLE_AND_TWO_COLUMNS`).

### Request Example
```json
{
  "requests": [
    {
      "createSlide": {
        "objectId": "PAGE_ID",
        "insertionIndex": 3,
        "slideLayoutReference": {
          "predefinedLayout": "TITLE_AND_TWO_COLUMNS"
        }
      }
    }
  ]
}
```

### Response
#### Success Response (200)
- **writeControl** (object) - Contains control-related information for the write request.
  - **requiredRevisionId** (string) - The unique ID for the newly created revision of the presentation.

#### Response Example
```json
{
  "writeControl": {
    "requiredRevisionId": "<revision_id>"
  }
}
```
```

--------------------------------

### Iterate Through Slides and Count Elements in Go

Source: https://developers.google.com/workspace/slides/api/quickstart/go_hl=ru

Iterates through the slides of a retrieved Google Slides presentation and prints the number of elements on each slide. This code follows the retrieval of presentation data and assumes 'presentation' is a valid object. It uses the 'fmt' package for printing and requires a presentation object with a 'Slides' field, where each slide has an 'Elements' field.

```go
for i, slide := range presentation.Slides {
	fmt.Printf("- Slide #%d contains %d elements.\n", (i + 1),
		len(slide.Page.PageProperties.AutoLayout):
		len(slide.Page.PageProperties.Groups):
		len(slide.Page.PageProperties.Headers):
		len(slide.Page.PageProperties.Layout):
		len(slide.Page.PageProperties.Notes):
		len(slide.Page.PageProperties.Placeholders):
		len(slide.Page.PageProperties.Sounds):
		len(slide.Page.PageProperties.Tables):
		len(slide.Page.PageProperties.Texts):
		len(slide.Page.PageProperties.Videos))
}
```

--------------------------------

### GET /v1/presentations/{presentationId}

Source: https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations/response

Retrieves a presentation.

```APIDOC
## GET /v1/presentations/{presentationId}

### Description
Retrieves the presentation at the given ID.

### Method
GET

### Endpoint
/v1/presentations/{presentationId}

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to retrieve.

#### Query Parameters
- **fields** (string) - Optional - A comma-separated list of presentation fields to return. Defaults to all fields.
- **revisionId** (string) - Optional - The revision ID of the presentation to retrieve.

### Response
#### Success Response (200)
- **presentationId** (string) - The ID of the presentation.
- **slides** (array of `Slide`) - The slides in the presentation.
- **slideProperties** (`SlideProperties`) - Properties of the slides.
- **masterSlides** (array of `MasterSlide`) - The master slides in the presentation.
- **layouts** (array of `Layout`) - The layouts in the presentation.
- **notesMaster** (`NotesMaster`) - The notes master for the presentation.
- **title** (string) - The title of the presentation.
- **locale** (string) - The locale of the presentation.
- **timeZone** (string) - The time zone of the presentation.

#### Response Example
```json
{
  "presentationId": "12345abcd",
  "slides": [
    {
      "objectId": "slide1",
      "pageType": "SLIDE",
      "slideProperties": {
        "pageNumber": 1,
        "pageType": "SLIDE"
      }
    }
  ],
  "title": "Example Presentation"
}
```
```

--------------------------------

### Google Slides API Codelab

Source: https://developers.google.com/workspace/slides/api/samples_hl=hi

Learn how to use the Google Slides API as a custom presentation tool for analyzing software licenses. This codelab guides you through querying open-source code on GitHub with BigQuery and generating slide decks with the Slides API.

```APIDOC
## Google Slides API Codelab

### Description
This codelab teaches you how to use the Google Slides API as a custom presentation tool for analyzing the most used software licenses. You will learn how to query all open source code on GitHub using BigQuery and then use the Slides API to create a slide deck to showcase your findings.

### Method
N/A (Codelab - instructional)

### Endpoint
N/A (Codelab - instructional)

### Parameters
N/A

### Request Example
N/A

### Response
N/A
```

--------------------------------

### Create Presentation using Google Slides API (PHP, Python, Ruby)

Source: https://developers.google.com/workspace/slides/api/guides/presentations_hl=es

Demonstrates how to create a new presentation with a given title using the Google Slides API. It includes code examples for PHP, Python, and Ruby. Ensure you have the necessary OAuth2 credentials and scopes configured for Google Drive access.

```php
<?php

/**
 * Creates the Presentation the user has access to.
 * Load pre-authorized application credentials from the environment.
 * TODO(developer) - See https://developers.google.com/identity
 * for guides on implementing OAuth2 for your application. */
function createPresentation(string $title):
    Google_Service_Slides_Presentation
{
    $client = new GoogleClient();
    $client->useApplicationDefaultCredentials();
    $client->addScope(GoogleServiceDrive::DRIVE);
    $service = new Google_Service_Slides($client);
    try {
        $presentation = new Google_Service_Slides_Presentation($title);
        //creating a presentation
        $presentation = $service->presentations->create($presentation);
        printf("Created presentation with ID: %s\n", $presentation->presentationId);
        return $presentation;
    } catch (Exception $e) {
        echo 'Message: ' . $e->getMessage();
    }
}

```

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

```ruby
body = Google::Apis::SlidesV1::Presentation.new
body.title = title
presentation = slides_service.create_presentation(body)
puts "Created presentation with ID: #{presentation.presentation_id}"

```

--------------------------------

### Installieren von Node.js-Bibliotheken für Google Slides API

Source: https://developers.google.com/workspace/slides/api/quickstart/nodejs_hl=de

Installiert die notwendigen npm-Pakete für die Interaktion mit der Google Slides API und die lokale Authentifizierung. Dies sind die primären Abhängigkeiten für die Ausführung der Beispielanwendung.

```bash
npm install googleapis@105 @google-cloud/local-auth@2.1.0 --save
```

--------------------------------

### Create Linked Sheets Chart in Java - Slides API

Source: https://developers.google.com/workspace/slides/api/guides/add-chart_hl=ru

This Java code snippet demonstrates how to create a linked Google Sheets chart within a Google Slides presentation. It utilizes the Google Slides API client library for Java. This example assumes necessary setup and authentication are already in place. Input parameters include presentation ID, spreadsheet ID, chart ID, and page ID. The output is a confirmation message printed to the console.

```java
// TODO(developer): Uncomment the following lines and replace with your values.
// String presentationId = "YOUR_PRESENTATION_ID";
// String spreadsheetId = "YOUR_SPREADSHEET_ID";
// String sheetChartId = "YOUR_SHEET_CHART_ID";
// String pageId = "YOUR_PAGE_ID";

// Create a Dimension object for the size of the chart.
Dimension emu4M = new Dimension().setMagnitude(4000000).setUnit("EMU");

// Define the chart's ID.
String presentationChartId = "MyEmbeddedChart";

// Create the request to insert the chart.
List<Request> requests = new ArrayList<>();
requests.add(new Request()
    .setCreateSheetsChart(new CreateSheetsChartRequest()
        .setObjectId(presentationChartId)
        .setSpreadsheetId(spreadsheetId)
        .setChartId(sheetChartId)
        .setLinkingMode(CreateSheetsChartRequest.LinkingMode.LINKED)
        .setElementProperties(new PageElementProperties()
            .setPageObjectId(pageId)
            .setSize(new Size().setHeight(emu4M).setWidth(emu4M))
            .setTransform(new AffineTransform()
                .setScaleX(1.0)
                .setScaleY(1.0)
                .setTranslateX(100000.0)
                .setTranslateY(100000.0)
                .setUnit("EMU")))));

// Execute the request.
BatchUpdatePresentationRequest body = new BatchUpdatePresentationRequest().setRequests(requests);
slidesService.presentations().batchUpdate(presentationId, body).execute();

System.out.printf("Added a linked Sheets chart with ID: %s", presentationChartId);
```

--------------------------------

### Retrieve Presentation Data (Go)

Source: https://developers.google.com/workspace/slides/api/quickstart/go_hl=ru

This Go code snippet demonstrates how to fetch presentation data from the Google Slides API using a presentation ID. It includes error handling for the API request.

```go
presentationId := "1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc"
presentation, err := srv.Presentations.Get(presentationId).Do()
if err != nil {
	log.Fatalf("Unable to retrieve data from presentation: %v", err)
}
```

--------------------------------

### Create Google Slides Presentation (Java)

Source: https://developers.google.com/workspace/slides/api/guides/presentations_hl=ru

Demonstrates how to create a new Google Slides presentation using the Slides API in Java. This example requires setting up the Slides service client and then calling the `presentations().create()` method with specified fields. It includes necessary imports for the Google API client libraries.

```java
import com.google.api.client.http.HttpRequestInitializer;
import com.google.api.client.http.javanet.NetHttpTransport;
import com.google.api.client.json.gson.GsonFactory;
import com.google.api.services.slides.v1.Slides;

```

--------------------------------

### Retrieve OAuth2 Token from Web - Go

Source: https://developers.google.com/workspace/slides/api/quickstart/go

This Go function, `getTokenFromWeb`, facilitates the OAuth2 authorization code grant flow. It generates an authorization URL, prints it to the console, and prompts the user to input the authorization code received from the browser. It then uses this code to retrieve an access token. Dependencies include the `golang.org/x/oauth2` and `fmt` packages.

```Go
func getTokenFromWeb(config *oauth2.Config) *oauth2.Token {
	authURL := config.AuthCodeURL("state-token", oauth2.AccessTypeOffline)
	fmt.Printf("Go to the following link in your browser then type the "+
		"authorization code: \n%v\n", authURL)

	var authCode string
	if _, err := fmt.Scan(&authCode); err != nil {
		log.Fatalf("Unable to read authorization code: %v", err)
	}

	tok, err := config.Exchange(context.Background(), authCode)
	if err != nil {
		log.Fatalf("Unable to retrieve token from web: %v", err)
	}
	return tok
}
```

--------------------------------

### Encode Token to JSON in Go

Source: https://developers.google.com/workspace/slides/api/quickstart/go

This Go snippet demonstrates how to encode a token into JSON format and write it to a file. It utilizes the standard library's encoding/json package and assumes a file object 'f' and a token object are available.

```go
json.NewEncoder(f).Encode(token)
}
```

--------------------------------

### Retrieve OAuth2 Token from Local File (Go)

Source: https://developers.google.com/workspace/slides/api/quickstart/go_hl=ru

This function retrieves an OAuth2 token from a specified local file. It opens the file, decodes the JSON content into an oauth2.Token struct, and returns the token and any potential error. Ensure the file contains valid JSON representing an OAuth2 token.

```Go
func tokenFromFile(file string) (*oauth2.Token, error) {
	f, err := os.Open(file)
	if err != nil {
		return nil, err
	}
	defer f.Close()
	tok := &oauth2.Token{}
	err = json.NewDecoder(f).Decode(tok)
	return tok, err
}
```

--------------------------------

### GET /v1/presentations/{presentationId}/pages/{pageObjectId}

Source: https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations.pages/get_hl=es-419

Retrieves the latest version of a specific page within a Google Slides presentation.

```APIDOC
## GET /v1/presentations/{presentationId}/pages/{pageObjectId}

### Description
Retrieves the latest version of the specified page in the presentation.

### Method
GET

### Endpoint
`https://slides.googleapis.com/v1/presentations/{presentationId}/pages/{pageObjectId}`

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to retrieve.
- **pageObjectId** (string) - Required - The ID of the page object to retrieve.

#### Request Body
The request body should be empty.

### Response
#### Success Response (200)
Returns an instance of `Page` containing the page details.

#### Response Example
```json
{
  "objectId": "string",
  "pageType": "string",
  "slideProperties": {
    "pageType": "string",
    "size": {
      "width": {
        "magnitude": 0.0,
        "unit": "string"
      },
      "height": {
        "magnitude": 0.0,
        "unit": "string"
      }
    },
    "template": {
      "layoutReference": {
        "objectId": "string",
        "templateId": "string"
      },
      "slideId": "string"
    },
    "placeholderSizes": [
      {
        "type": "string",
        "fractionalOffset": {
          "x": 0.0,
          "y": 0.0
        },
        "fractionalScale": {
          "x": 0.0,
          "y": 0.0
        }
      }
    ]
  },
  "layouts": [
    {
      "objectId": "string",
      "layoutProperties": {
        "name": "string",
        "displayName": "string",
        "colorScheme": {
          "colors": [
            {
              "color": {
                "rgbColor": {
                  "red": 0.0,
                  "green": 0.0,
                  "blue": 0.0,
                  "alpha": 0.0
                }
              },
              "useGoogleColor": true
            }
          ]
        },
        "masterId": "string"
      },
      "entityId": "string",
      "variantId": "string"
    }
  ]
}
```
### Authorization
Requires one of the following OAuth scopes:
- `https://www.googleapis.com/auth/drive`
- `https://www.googleapis.com/auth/drive.file`
- `https://www.googleapis.com/auth/drive.readonly`
- `https://www.googleapis.com/auth/presentations`
- `https://www.googleapis.com/auth/presentations.readonly`
```

--------------------------------

### Getting Presentation Details

Source: https://developers.google.com/workspace/slides/api/samples/slides

This sample shows how to retrieve the details of an existing Google Slides presentation, including its slides, content, and formatting.

```APIDOC
## GET /v1/presentations/{presentationId}

### Description
Gets a presentation.

### Method
GET

### Endpoint
`https://slides.googleapis.com/v1/presentations/{presentationId}`

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The Google Slides presentation ID.

#### Query Parameters
- **fields** (string) - Optional - Selector specifying which fields to include in a partial response.

### Request Example
```
GET https://slides.googleapis.com/v1/presentations/12345abcdefg
```

### Response
#### Success Response (200)
- **presentationId** (string) - The ID of the presentation.
- **slides** (array) - The slides in the presentation.
- **info** (object) - The revision ID of the presentation.

#### Response Example
```json
{
  "presentationId": "12345abcdefg",
  "slides": [
    {
      "pageId": "a1b2c3d4e5",
      "pageType": "SLIDE",
      "slideProperties": {
        "pageNumber": 1
      }
    }
  ],
  "info": {
    "revisionId": "1"
  }
}
```
```

--------------------------------

### Google Slides API - Authorize Credentials for Desktop App

Source: https://developers.google.com/workspace/slides/api/quickstart/go_hl=zh-tw

To authenticate users and access user data in your application, create one or more OAuth 2.0 Client IDs. Google's OAuth servers use the client ID to identify individual applications.

```APIDOC
## Authorize Credentials for Desktop App

### Description
Create OAuth 2.0 Client IDs to authenticate users and access user data. Download the JSON file containing these credentials and save it as `credentials.json`.

### Method
N/A (This is a console action)

### Endpoint
N/A

### Parameters
N/A

### Request Example
N/A

### Response
N/A

**Steps:**
1. Go to the Google Cloud Console, navigate to 'Menu' > **Google Auth platform** > 'Clients'.
2. Click 'Create Client'.
3. Select 'Application type' > 'Desktop app'.
4. Enter a name for the credential in the 'Name' field.
5. Click 'Create'.
6. Save the downloaded JSON file as `credentials.json` in your working directory.
```

--------------------------------

### Get Presentation

Source: https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations

Retrieves the latest version of a specified presentation.

```APIDOC
## GET /v1/presentations/{presentationId}

### Description
Gets the latest version of the specified presentation.

### Method
GET

### Endpoint
/v1/presentations/{presentationId}

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to retrieve.

### Response
#### Success Response (200)
- **presentationId** (string) - The ID of the presentation.
- **slides** (array) - A list of slides in the presentation.

#### Response Example
```json
{
  "presentationId": "1a2b3c4d5e",
  "slides": [
    {
      "pageId": "abcdef123",
      "slideProperties": {
        "size": {
          "width": {
            "magnitude": 12800000,
            "unit": "EMU"
          },
          "height": {
            "magnitude": 7200000,
            "unit": "EMU"
          }
        }
      }
    }
  ]
}
```
```

--------------------------------

### Handle Token Retrieval Errors (Go)

Source: https://developers.google.com/workspace/slides/api/quickstart/go_hl=ru

This snippet demonstrates how to handle errors that occur during token retrieval from a web source. If an error is encountered, it logs a fatal error message with the error details and exits the program. This is typically used after an authorization attempt fails.

```Go
log.Fatalf("Unable to retrieve token from web: %v", err)
```

--------------------------------

### Create a Slide using Google Slides API

Source: https://developers.google.com/workspace/slides/api/samples_hl=de

Demonstrates how to create a new slide in a Google Slides presentation using the Slides API. This involves constructing the appropriate API request to add a slide. It's a fundamental operation for programmatically building presentations.

```HTTP
POST https://slides.googleapis.com/v1/presentations/PRESENTATION_ID:batchUpdate
{
  "requests": [
    {
      "createSlide": {
        "objectId": "YOUR_SLIDE_OBJECT_ID",
        "slideLayoutReference": {
          "predefinedLayout": "TITLE_ONLY"
        }
      }
    }
  ]
}
```

--------------------------------

### Copy Presentation

Source: https://developers.google.com/workspace/slides/api/guides/presentations

This section details how to copy an existing Google Slides presentation using the API. It includes code examples in PHP and Python.

```APIDOC
## POST /v1/presentations/{presentationId}:batchUpdate

### Description
Copies an existing Google Slides presentation. You can specify a new title for the copied presentation.

### Method
POST

### Endpoint
/v1/presentations/{presentationId}:batchUpdate

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to copy.

#### Request Body
```json
{
  "requests": [
    {
      "copySlide": {
        "slideId": "string",
        "insertionIndex": "integer"
      }
    }
  ]
}
```

### Request Example
```json
{
  "requests": [
    {
      "copySlide": {
        "slideId": "your-slide-id",
        "insertionIndex": 0
      }
    }
  ]
}
```

### Response
#### Success Response (200)
- **replies** (array) - A list of replies corresponding to the requests.
  - **copySlide** (object) - The result of a copy slide request.
    - **aSponsoredId** (string) - The ID of the newly created slide.

#### Response Example
```json
{
  "replies": [
    {
      "copySlide": {
        "aSponsoredId": "new-slide-id"
      }
    }
  ]
}
```
```

```APIDOC
## PHP - Copy Presentation

### Description
This PHP function demonstrates how to copy a Google Slides presentation using the Google Drive API. It takes the presentation ID and a new title for the copy as input.

### Method
POST (via Google Drive API)

### Endpoint
(Implicitly uses Drive API for file copy)

### Parameters
- **$presentationId** (string) - Required - The ID of the presentation to copy.
- **$copyTitle** (string) - Required - The desired title for the copied presentation.

### Request Example
(See code below for internal structure)

### Response
- **presentationCopyId** (string) - The ID of the newly created presentation copy.

### Code Example
```php
<?php

use GoogleClient;
use GoogleServiceDrive;
use GoogleServiceDriveDriveFile;

function copyPresentation($presentationId, $copyTitle)
{
    /* Load pre-authorized user credentials from the environment.
   TODO(developer) - See https://developers.google.com/identity for
    guides on implementing OAuth2 for your application. */
    $client = new Client();
    $client->useApplicationDefaultCredentials();
    $client->addScope(Drive::DRIVE);
    $driveService = new Drive($client);

    try {
        $copy = new DriveFile(array(
            'name' => $copyTitle
        ));
        $driveResponse = $driveService->files->copy($presentationId, $copy);
        $presentationCopyId = $driveResponse->id;
        printf("Copy created at:%s\n ", $presentationCopyId);
        return $presentationCopyId;
    } catch (Exception $e) {
        echo 'Message: ' . $e->getMessage();
    }
}
```
```

```APIDOC
## Python - Copy Presentation

### Description
This Python function demonstrates how to copy a Google Slides presentation using the Google Drive API. It takes the presentation ID and a new title for the copy as input.

### Method
POST (via Google Drive API)

### Endpoint
(Implicitly uses Drive API for file copy)

### Parameters
- **presentation_id** (str) - Required - The ID of the presentation to copy.
- **copy_title** (str) - Required - The desired title for the copied presentation.

### Request Example
(See code below for internal structure)

### Response
- **presentation_copy_id** (str) - The ID of the newly created presentation copy.

### Code Example
```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def copy_presentation(presentation_id, copy_title):
    """Copies a presentation.

    Args:
        presentation_id: The ID of the presentation to copy.
        copy_title: The title for the new presentation.

    Returns:
        The ID of the copied presentation.
    """
    try:
        # Get credentials and create service client. Optionally, pass an explicit client
        # to the `service` argument. These credentials must have the chosen scopes.
        creds, project = google.auth.default(scopes=["https://www.googleapis.com/auth/drive"])

        # Build the service object.
        service = build("slides", "v1", credentials=creds)

        # Call the Slides API to create a copy.
        response = service.presentations().copy(presentationId=presentation_id, body={
            "name": copy_title
        }).execute()

        presentation_copy_id = response.get("presentationId")
        print(f"Created copied presentation with ID: {presentation_copy_id}")
        return presentation_copy_id

    except HttpError as error:
        # Handle errors from the API.
        print(f"An API error occurred: {error}")
        return None


if __name__ == "__main__":
    # TODO(developer): Uncomment and replace these variables
    # copied_presentation_id = copy_presentation(
    #     "REPLACE_WITH_PRESENTATION_ID", "My Copied Presentation"
    # )
    pass
```
```

--------------------------------

### Retrieve OAuth Token from Web Request (Go)

Source: https://developers.google.com/workspace/slides/api/quickstart/go

This Go function exchanges an authorization code for an OAuth 2.0 token using the provided configuration. It handles potential errors during the token exchange process and logs fatal errors if the token cannot be retrieved. The function returns the obtained token.

```Go
tok, err := config.Exchange(context.TODO(), authCode)
if err != nil {
	log.Fatalf("Unable to retrieve token from web: %v", err)
}
return tok
}
```

--------------------------------

### Batching Considerations

Source: https://developers.google.com/workspace/slides/api/guides/batch_hl=bn

Understand the limits, quotas, and considerations when performing batch updates with the Google Slides API.

```APIDOC
## Limits, Quotas, and Dependency Considerations

Here are other items to consider when batch updating:
  * Each batch request, including all sub-requests, counts as one API request toward your usage limits.
  * A batch request is authenticated once. This single authentication request applies to all batch update objects within that request.
  * The server processes sub-requests in the same order they appear in the batch request. Subsequent sub-requests may depend on the actions taken during the previous sub-request. For example, in the same batch request, users could insert text into an existing document and then style it.
```

--------------------------------

### Add Image to Slide using Google Slides API

Source: https://developers.google.com/workspace/slides/api/samples/writing_hl=id

This example shows how to add an image to a slide using the `CreateImageRequest` within the `presentations.batchUpdate` method. The image is fetched using a provided URL, and its size and position on the slide are defined. This operation requires the presentation ID, page ID, and the image URL.

```json
{
  "requests": [
    {
      "createImage": {
        "url": "IMAGE_URL",
        "elementProperties": {
          "pageObjectId":  "PAGE_ID",
          "size": {
            "width": {
              "magnitude": 30,
              "unit": "PT"
            },
            "height": {
              "magnitude": 30,
              "unit": "PT"
            }
          },
          "transform": {
            "scaleX": 1,
            "scaleY": 1,
            "translateX": 200,
            "translateY": 100,
            "unit": "PT"
          }
        }
      }
    }
  ]
}
```

--------------------------------

### HTTP GET Request to Retrieve a Page

Source: https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations.pages/get_hl=es-419

This snippet demonstrates the basic HTTP GET request to retrieve a specific page from a Google Slides presentation. It requires the presentation ID and the page object ID as path parameters. The request body is empty, and the response will contain a `Page` object if successful. Authorization with specific scopes is required.

```http
GET https://slides.googleapis.com/v1/presentations/{presentationId}/pages/{pageObjectId}
```

--------------------------------

### Copy Presentation

Source: https://developers.google.com/workspace/slides/api/guides/presentations

This section details how to copy an existing Google Slides presentation. It outlines the necessary parameters and provides code examples in JavaScript.

```APIDOC
## POST /v1/presentations/{presentationId}:copy

### Description
Copies an existing presentation.

### Method
POST

### Endpoint
/v1/presentations/{presentationId}:copy

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to copy.

#### Query Parameters
None

#### Request Body
- **name** (string) - Optional - The name for the new presentation.
- **location** (object) - Optional - The location to create the new presentation. For example, a folder ID.
  - **type** (string) - Optional - The type of location.
  - **folderId** (string) - Optional - The ID of the folder.

### Request Example
```json
{
  "name": "Copy of My Presentation",
  "location": {
    "folderId": "12345"
  }
}
```

### Response
#### Success Response (200)
- **presentation** (object) - The newly created presentation.
  - **presentationId** (string) - The ID of the new presentation.
  - **presentationFid** (string) - The FID of the new presentation.
  - **title** (string) - The title of the new presentation.

#### Response Example
```json
{
  "presentation": {
    "presentationId": "newPresentationId",
    "presentationFid": "newPresentationFid",
    "title": "Copy of My Presentation"
  }
}
```
```

--------------------------------

### 'fields' Parameter Example: Selecting Fields within an Array

Source: https://developers.google.com/workspace/slides/api/guides/performance_hl=zh-cn

Demonstrates how to use the 'fields' parameter to select a specific field from all elements within an array. This example retrieves only the 'title' field from each element in the 'items' array.

```url
items/title
```

--------------------------------

### Authenticate and Load Google Slides API - JavaScript

Source: https://developers.google.com/workspace/slides/api/quickstart/javascript

This code snippet handles the authentication process for the Google Slides API using Google Sign-In. It checks if the user is signed in and then loads the Slides API client library. It assumes the Google API client and platform libraries are already loaded.

```javascript
function execute(callback) {
  gapi.load('client:auth2', () => {
    gapi.client.init({
      'apiKey': 'YOUR_API_KEY',
      'clientId': 'YOUR_CLIENT_ID.apps.googleusercontent.com',
      'scope': 'https://www.googleapis.com/auth/presentations',
      'discoveryDocs': [
        'https://slides.googleapis.com/$discovery/rest'
      ]
    }).then(() => {
      // Ensure the user is signed in.
      if (gapi.auth2.getAuthInstance().isSignedIn.get()) {
        callback();
      } else {
        google.accounts.id.prompt();
      }
    }, onerror);
  });
}

function onerror(error) {
  console.error(error);
}
```

--------------------------------

### Node.js Slides API Text Merging Setup

Source: https://developers.google.com/workspace/slides/api/guides/merge_hl=ar

This Node.js snippet outlines the setup for merging text into a Google Slides presentation. It uses `google-auth-library` for authentication and `googleapis` to interact with the Slides and Drive APIs, requiring scopes for both services.

```JavaScript
import {GoogleAuth} from 'google-auth-library';
import {google} from 'googleapis';

/**
 * Merges text from a spreadsheet into a template presentation.
 * @param {string} templatePresentationId The ID of the template presentation.
 * @param {string} dataSpreadsheetId The ID of the spreadsheet containing the data.
 */
async function textMerging(templatePresentationId, dataSpreadsheetId) {
  // Authenticate with Google and get an authorized client.
  const auth = new GoogleAuth({
    scopes: [
      'https://www.googleapis.com/auth/presentations',
      'https://www.googleapis.com/auth/drive',
    ]
  });
  const client = await auth.getClient();
  const sheets = google.sheets({version: 'v4', auth: client});
  const drive = google.drive({version: 'v3', auth: client});
  const slides = google.slides({version: 'v1', auth: client});

  // ... rest of the implementation to fetch data and perform merge ...
}

```

--------------------------------

### GET /v1/presentations/{presentationId}

Source: https://developers.google.com/workspace/slides/api/limits

Retrieves a presentation.

```APIDOC
## GET /v1/presentations/{presentationId}

### Description
Retrieves a presentation, including all slides and page elements.

### Method
GET

### Endpoint
/v1/presentations/{presentationId}

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to retrieve.

#### Query Parameters
None

#### Request Body
None

### Request Example
```
GET /v1/presentations/presentationId123
```

### Response
#### Success Response (200)
- **presentationId** (string) - The ID of the presentation.
- **slides** (array of `Slide`) - The slides in the presentation.

#### Response Example
```json
{
  "presentationId": "presentationId123",
  "slides": [
    {
      "objectId": "slideObjectId1",
      "pageElements": [
        {
          "objectId": "elementObjectId1",
          "size": {
            "width": {
              "magnitude": 60000000,
              "unit": "EM"
            },
            "height": {
              "magnitude": 45000000,
              "unit": "EM"
            }
          }
        }
      ]
    }
  ]
}
```
```

--------------------------------

### Get Presentation Page

Source: https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations.pages/get_hl=hi

Retrieves a specific page from a presentation. This method requires authentication and specifies the presentation ID and the page object ID.

```APIDOC
## GET /v1/presentations/{presentationId}/pages/{pageObjectId}

### Description
Retrieves a specific page from a presentation.

### Method
GET

### Endpoint
`https://slides.googleapis.com/v1/presentations/{presentationId}/pages/{pageObjectId}`

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to retrieve.
- **pageObjectId** (string) - Required - The object ID of the page to retrieve.

#### Request Body
This request body should be empty.

### Response
#### Success Response (200)
- **Page** (object) - An instance of the Page object representing the requested page.

#### Response Example
```json
{
  "objectId": "somePageObjectId",
  "pageType": "PRESENTATION",
  "slideProperties": {
    "size": {
      "width": {
        "magnitude": 12800000,
        "unit": "EMU"
      },
      "height": {
        "magnitude": 7200000,
        "unit": "EMU"
      }
    }
  }
}
```

### Scopes
- `https://www.googleapis.com/auth/drive`
- `https://www.googleapis.com/auth/drive.file`
- `https://www.googleapis.com/auth/drive.readonly`
- `https://www.googleapis.com/auth/presentations`
- `https://www.googleapis.com/auth/presentations.readonly`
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

### Save OAuth Token to JSON file

Source: https://developers.google.com/workspace/slides/api/quickstart/go

This function saves an OAuth token to a specified file path in JSON format. It handles file creation, writing, and error checking. The token is encoded using `encoding/json` and written to a file with read/write permissions for the owner.

```go
// Saves a token to a file path.
func saveToken(path string, token *oauth2.Token) {
	fmt.Printf("Saving credential file to: %s\n", path)
	f, err := os.OpenFile(path, os.O_RDWR|os.O_CREATE|os.O_TRUNC, 0600)
	if err != nil {
		log.Fatalf("Unable to cache oauth token: %v", err)
	}
	defer f.Close()
	json.NewEncoder(f).Encode(token)
}
```

--------------------------------

### Obtain and Save OAuth2 Token in Go

Source: https://developers.google.com/workspace/slides/api/quickstart/go_hl=ru

This function retrieves an OAuth2 token from the web by directing the user to an authorization URL and then scanning their input. It uses the 'oauth2' package for handling OAuth2 flows and 'fmt' for input/output operations. The function returns the obtained token.

```go
func getTokenFromWeb(config *oauth2.Config) *oauth2.Token {
	authURL := config.AuthCodeURL("state-token", oauth2.AccessTypeOffline)
	fmt.Printf("Go to the following link in your browser then type the "+
		"authorization code: \n%v\n", authURL)

	var authCode string
	if _, err := fmt.Scan(&authCode); err != nil {
		panic(fmt.Sprintf("Unable to read authorization code %v", err))
	}

	tok, err := config.Exchange(context.TODO(), authCode)
	if err != nil {
		panic(fmt.Sprintf("Unable to retrieve token from web %v", err))
	}
	return tok
}
```

--------------------------------

### Create Slide using Go Client Library

Source: https://developers.google.com/workspace/slides/api/guides/create-slide_hl=pl

This snippet demonstrates how to add a new slide to a Google Slides presentation using the Go client library for the Slides API. It mirrors the functionality of the Apps Script example.

```APIDOC
## POST /batchUpdate

### Description
Adds a new slide to a Google Slides presentation using the Go client library.

### Method
POST

### Endpoint
`https://slides.googleapis.com/v1/presentations/{presentationId}:batchUpdate`

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to add the slide to.

#### Query Parameters
None

#### Request Body
- **requests** (array) - Required - An array of requests to perform.
  - **createSlide** (object) - Object for creating a slide.
    - **objectId** (string) - Optional - The ID to assign to the new slide. If not provided, one will be generated.
    - **insertionIndex** (int64) - Optional - The position at which to insert the slide. Defaults to the end of the presentation.
    - **slideLayoutReference** (object) - Optional - Specifies the slide layout to use.
      - **predefinedLayout** (string) - Required if `slideLayoutReference` is present - The predefined layout type (e.g., 'TITLE_AND_TWO_COLUMNS').

### Request Example
```json
{
  "requests": [
    {
      "createSlide": {
        "objectId": "MyNewSlide_001",
        "insertionIndex": 1,
        "slideLayoutReference": {
          "predefinedLayout": "TITLE_AND_TWO_COLUMNS"
        }
      }
    }
  ]
}
```

### Response
#### Success Response (200)
- **replies** (array) - An array of reply objects corresponding to each request.
  - **createSlide** (object) - Contains information about the created slide.
    - **objectId** (string) - The ID of the newly created slide.

#### Response Example
```json
{
  "replies": [
    {
      "createSlide": {
        "objectId": "MyNewSlide_001"
      }
    }
  ]
}
```
```

--------------------------------

### Save OAuth Token to File in Go

Source: https://developers.google.com/workspace/slides/api/quickstart/go_hl=ru

This function saves an OAuth2 token to a specified file path. It handles file creation, writing, and potential errors. The token is encoded in JSON format.

```go
func saveToken(path string, token *oauth2.Token) {
	fmt.Printf("Saving credential file to: %s\n", path)
	f, err := os.OpenFile(path, os.O_RDWR|os.O_CREATE|os.O_TRUNC, 0600)
	if err != nil {
		log.Fatalf("Unable to cache oauth token: %v", err)
	}
	defer f.Close()
	json.NewEncoder(f).Encode(token)
}
```

--------------------------------

### Authenticate and Retrieve Presentation Details - Java

Source: https://developers.google.com/workspace/slides/api/quickstart/java_hl=it

This Java code snippet demonstrates how to authenticate with the Google Slides API using OAuth 2.0 and retrieve details about a presentation. It requires Google API client libraries and a `credentials.json` file. The output includes the number of slides and elements per slide in the specified presentation.

```java
import com.google.api.client.auth.oauth2.Credential;
import com.google.api.client.extensions.java6.auth.oauth2.AuthorizationCodeInstalledApp;
import com.google.api.client.extensions.jetty.auth.oauth2.LocalServerReceiver;
import com.google.api.client.googleapis.auth.oauth2.GoogleAuthorizationCodeFlow;
import com.google.api.client.googleapis.auth.oauth2.GoogleClientSecrets;
import com.google.api.client.googleapis.javanet.GoogleNetHttpTransport;
import com.google.api.client.http.javanet.NetHttpTransport;
import com.google.api.client.json.JsonFactory;
import com.google.api.client.json.gson.GsonFactory;
import com.google.api.client.util.store.FileDataStoreFactory;
import com.google.api.services.slides.v1.Slides;
import com.google.api.services.slides.v1.SlidesScopes;
import com.google.api.services.slides.v1.model.Page;
import com.google.api.services.slides.v1.model.Presentation;
import java.io.FileNotFoundException;
import java.io.IOException;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.security.GeneralSecurityException;
import java.util.Collections;
import java.util.List;

public class SlidesQuickstart {
  private static final String APPLICATION_NAME = "Google Slides API Java Quickstart";
  private static final JsonFactory JSON_FACTORY = GsonFactory.getDefaultInstance();
  private static final String TOKENS_DIRECTORY_PATH = "tokens";

  /**
   * Global instance of the scopes required by this quickstart.
   * If modifying these scopes, delete your previously saved tokens/ folder.
   */
  private static final List<String> SCOPES =
      Collections.singletonList(SlidesScopes.PRESENTATIONS_READONLY);
  private static final String CREDENTIALS_FILE_PATH = "/credentials.json";

  /**
   * Creates an authorized Credential object.
   *
   * @param HTTP_TRANSPORT The network HTTP Transport.
   * @return An authorized Credential object.
   * @throws IOException If the credentials.json file cannot be found.
   */
  private static Credential getCredentials(final NetHttpTransport HTTP_TRANSPORT)
      throws IOException {
    // Load client secrets.
    InputStream in = SlidesQuickstart.class.getResourceAsStream(CREDENTIALS_FILE_PATH);
    if (in == null) {
      throw new FileNotFoundException("Resource not found: " + CREDENTIALS_FILE_PATH);
    }
    GoogleClientSecrets clientSecrets = 
        GoogleClientSecrets.load(JSON_FACTORY, new InputStreamReader(in));

    // Build flow and trigger user authorization request.
    GoogleAuthorizationCodeFlow flow = new GoogleAuthorizationCodeFlow.Builder(
        HTTP_TRANSPORT, JSON_FACTORY, clientSecrets, SCOPES) 
        .setDataStoreFactory(new FileDataStoreFactory(new java.io.File(TOKENS_DIRECTORY_PATH)))
        .setAccessType("offline")
        .build();
    LocalServerReceiver receiver = new LocalServerReceiver.Builder().setPort(8888).build();
    return new AuthorizationCodeInstalledApp(flow, receiver).authorize("user");
  }

  public static void main(String... args) throws IOException, GeneralSecurityException {
    // Build a new authorized API client service.
    final NetHttpTransport HTTP_TRANSPORT = GoogleNetHttpTransport.newTrustedTransport();
    Slides service = 
        new Slides.Builder(HTTP_TRANSPORT, JSON_FACTORY, getCredentials(HTTP_TRANSPORT))
            .setApplicationName(APPLICATION_NAME)
            .build();

    // Prints the number of slides and elements in a sample presentation:
    // https://docs.google.com/presentation/d/1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc/edit
    String presentationId = "1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc";
    Presentation response = service.presentations().get(presentationId).execute();
    List<Page> slides = response.getSlides();

    System.out.printf("The presentation contains %s slides:\n", slides.size());
    for (int i = 0; i < slides.size(); ++i) {
      System.out.printf("- Slide #%s contains %s elements.\n", i + 1, 
          slides.get(i).getPageElements().size());
    }
  }
}
```

--------------------------------

### Google Slides API - Application Example: Markdown to Slides

Source: https://developers.google.com/workspace/slides/api/samples_hl=zh-tw

The Markdown to Slides command-line tool allows you to generate slide decks from Markdown files. You can use this to explore the Slides API, or fork the repository and modify the code to provide Slides output for your JavaScript applications.

```APIDOC
## Google Slides API - Application Example: Markdown to Slides

### Description
The Markdown to Slides command-line tool allows you to generate slide decks from Markdown files. You can use this to explore the Slides API, or fork the repository and modify the code to provide Slides output for your JavaScript applications.

### Endpoint
`./markdown-to-slides` (Conceptual command-line tool)
```

--------------------------------

### GET presentations.pages.other

Source: https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations.pages/other

Retrieves information about a page in a presentation.

```APIDOC
## GET presentations.pages.other

### Description
Retrieves information about a page in a presentation.

### Method
GET

### Endpoint
/v1/presentations/{presentationId}/pages/{pageObjectId}

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation.
- **pageObjectId** (string) - Required - The object ID of the page to retrieve.

### Request Example
```json
{
  "example": "GET https://slides.googleapis.com/v1/presentations/YOUR_PRESENTATION_ID/pages/YOUR_PAGE_ID"
}
```

### Response
#### Success Response (200)
- **objectId** (string) - The object ID of the page.
- **pageType** (string) - The type of the page (e.g., `PRESENTATION`).
- **pageProperties** (object) - The properties of the page.

#### Response Example
```json
{
  "example": "{\n  \"objectId\": \"1234567890\",\n  \"pageType\": \"PRESENTATION\",\n  \"pageProperties\": {\n    \"width\": {\n      \"magnitude\": 1280,\n      \"unit\": \"PIXEL\"\n    },\n    \"height\": {\n      \"magnitude\": 720,\n      \"unit\": \"PIXEL\"\n    }\n  }\n}"
}
```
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

### GET /v1/presentations/{presentationId}

Source: https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations/get

Retrieves the contents of a presentation.

```APIDOC
## GET /v1/presentations/{presentationId}

### Description
Retrieves the contents of a presentation.

### Method
GET

### Endpoint
/v1/presentations/{presentationId}

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to retrieve.

#### Query Parameters
(None specified)

#### Request Body
The request body must be empty.

### Request Example
(No request body example provided as it must be empty)

### Response
#### Success Response (200)
- **Presentation** (object) - If successful, the response body contains an instance of Presentation.

#### Response Example
(Response body example not provided, but will be a 'Presentation' object)

### Authorization Scopes
Requires one of the following OAuth scopes:
- https://www.googleapis.com/auth/drive
- https://www.googleapis.com/auth/drive.file
- https://www.googleapis.com/auth/drive.readonly
- https://www.googleapis.com/auth/presentations
- https://www.googleapis.com/auth/presentations.readonly
```

--------------------------------

### POST /v1/presentations/{PRESENTATION_ID}:batchUpdate (Create Slide and Modify Placeholders)

Source: https://developers.google.com/workspace/slides/api/samples/slides

This example shows how to create a slide using a predefined layout and then modify its title placeholder.

```APIDOC
## POST /v1/presentations/{PRESENTATION_ID}:batchUpdate

### Description
Creates a new slide with a specified layout and modifies its title placeholder. This allows for setting the title text directly upon slide creation.

### Method
POST

### Endpoint
`https://slides.googleapis.com/v1/presentations/{PRESENTATION_ID}:batchUpdate`

### Parameters
#### Path Parameters
- **PRESENTATION_ID** (string) - Required - The ID of the presentation to update.

#### Request Body
- **requests** (array) - Required - A list of requests to be executed.
  - **createSlide** (object) - Required - Defines the properties of the slide to be created.
    - **objectId** (string) - Optional - The ID to assign to the slide. If omitted, the API generates one.
    - **slideLayoutReference** (object) - Required - Specifies the layout for the new slide.
      - **predefinedLayout** (string) - Required - The name of the predefined layout to use (e.g., `TITLE_AND_TWO_COLUMNS`).
    - **placeholderIdMappings** (array) - Optional - Maps placeholder types to specific object IDs.
      - **objectId** (string) - Required - The ID of the placeholder shape to map.
      - **type** (object) - Required - Specifies the type of the placeholder.
        - **type** (string) - Required - The type of the placeholder (e.g., `TITLE`).

### Request Example
```json
{
  "requests": [
    {
      "createSlide": {
        "objectId": "PAGE_ID",
        "slideLayoutReference": {
          "predefinedLayout": "TITLE_AND_TWO_COLUMNS"
        },
        "placeholderIdMappings": [
          {
            "objectId": "TITLE_ID",
            "type": {
              "type": "TITLE"
            }
          }
        ]
      }
    }
  ]
}
```

### Response
#### Success Response (200)
- **writeControl** (object) - Contains control-related information for the write request.
  - **requiredRevisionId** (string) - The unique ID for the newly created revision of the presentation.

#### Response Example
```json
{
  "writeControl": {
    "requiredRevisionId": "<revision_id>"
  }
}
```
```

--------------------------------

### Initialize Google Slides API Client in Java

Source: https://developers.google.com/workspace/slides/api/quickstart/java_hl=ru

This snippet demonstrates the initialization of the Google Slides API client in Java. It includes necessary imports for authentication and API interaction, and sets up constants for the application name and token storage path. This is a foundational step for any application using the Slides API.

```java
import com.google.api.client.json.gson.GsonFactory;
import com.google.api.client.util.store.FileDataStoreFactory;
import com.google.api.services.slides.v1.Slides;
import com.google.api.services.slides.v1.SlidesScopes;
import com.google.api.services.slides.v1.model.Page;
import com.google.api.services.slides.v1.model.Presentation;
import java.io.FileNotFoundException;
import java.io.IOException;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.security.GeneralSecurityException;
import java.util.Collections;
import java.util.List;

public class SlidesQuickstart {
  private static final String APPLICATION_NAME = "Google Slides API Java Quickstart";
  private static final JsonFactory JSON_FACTORY = GsonFactory.getDefaultInstance();
  private static final String TOKENS_DIRECTORY_PATH = "tokens";

  /**
```

--------------------------------

### Google Apps Script for Slides API

Source: https://developers.google.com/workspace/slides/api/quickstart/apps-script_hl=vi

This example demonstrates how to create a Google Apps Script that calls the Google Slides API to retrieve and log information about a presentation.

```APIDOC
## GET /v1/presentations/{presentationId}

### Description
Retrieves a presentation, including all slides and their elements.

### Method
GET

### Endpoint
/v1/presentations/{presentationId}

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to retrieve.

### Request Example
```json
{
  "example": "// No request body for GET"
}
```

### Response
#### Success Response (200)
- **presentationId** (string) - The ID of the presentation.
- **slides** (array) - An array of slide objects, each containing page elements.
  - **pageElements** (array) - An array of elements on the slide.

#### Response Example
```json
{
  "example": {
    "presentationId": "1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc",
    "slides": [
      {
        "pageElements": [
          {
            "objectId": "12345",
            "elementProperties": { ... }
          }
        ]
      }
    ]
  }
}
```

## Google Apps Script Quickstart

### Description
This Google Apps Script logs the number of slides and elements in a specified Google Slides presentation.

### Method
Apps Script (client-side execution)

### Endpoint
N/A (Interacts with Google Slides API via Apps Script services)

### Parameters
#### Path Parameters
N/A

#### Query Parameters
N/A

#### Request Body
N/A

### Request Example
```javascript
/**
 * Creates a Slides API service object and logs the number of slides and
 * elements in a sample presentation: 
 * https://docs.google.com/presentation/d/1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc/edit
 */
function logSlidesAndElements() {
  const presentationId = '1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc';
  try {
    // Gets the specified presentation using presentationId
    const presentation = Slides.Presentations.get(presentationId);
    const slides = presentation.slides;
    // Print the number of slides and elements in presentation
    console.log('The presentation contains %s slides:', slides.length);
    for ( let i = 0; i < slides.length; i++) {
      console.log('- Slide # %s contains %s elements.', i + 1, slides[i].pageElements.length);
    }
  } catch (err) {
    // TODO (developer) - Handle  Presentation.get() exception from Slides API
    console.log('Failed to found Presentation with error %s', err.message);
  }
}
```

### Response
#### Success Response (Console Output)
- **Log messages** indicating the number of slides and elements per slide.

#### Response Example
```
The presentation contains 5 slides:
- Slide # 1 contains 3 elements.
- Slide # 2 contains 2 elements.
- Slide # 3 contains 4 elements.
- Slide # 4 contains 1 element.
- Slide # 5 contains 3 elements.
```
```

--------------------------------

### Retrieve Presentation Data using Slides API in Go

Source: https://developers.google.com/workspace/slides/api/quickstart/go

This code retrieves a Google Slides presentation by its ID. It utilizes a pre-existing Slides API service client and handles potential errors during the retrieval process. The output is a presentation object containing details about the slides.

```go
import (
	"context"
	"log"
	"fmt"

	"golang.org/x/oauth2"
	"google.golang.org/api/slides/v1"
	"google.golang.org/api/option"
)

func getPresentationData(ctx context.Context, client *oauth2.Client, presentationId string) *slides.Presentation {
	srv := createSlidesClient(ctx, client)
	presentation, err := srv.Presentations.Get(presentationId).Do()
	if err != nil {
		log.Fatalf("Unable to retrieve data from presentation: %v", err)
	}
	return presentation
}
```

--------------------------------

### Batch Request and Response Format

Source: https://developers.google.com/workspace/slides/api/guides/batch_hl=bn

Details on the structure of batch requests and responses for the Google Slides API.

```APIDOC
## Batching Details

A batch request contains a `batchUpdate` method call that includes multiple sub-requests, for example, add a slide and then format it.

Each request is validated before being applied. All sub-requests of a batch update are applied atomically. That is, if any request is invalid, the entire update fails, and none of the (potentially dependent) changes are applied.

Some requests provide information about the requests that were applied. For example, all batch update requests for adding objects return so that you can access the metadata of the newly added objects, such as the ID or title.

With this approach, you can create an entire Google document using a single API batch update request with multiple sub-requests.

### Format of a Batch Request

A request is a single JSON request containing multiple, nested sub-requests with one required property: `requests`. The requests are composed in an array of individual request objects. Each request uses JSON to represent the request object and contain its properties.

### Format of a Batch Response

The response to a batch request is similar in format to the request. The server response contains a complete answer of individual response objects. 

The property name of the main JSON object is given by `replies`. The replies are returned in an array, each reply occupying the same index sequence as the corresponding request in the request. Some requests do not have replies, and the reply in that array index is empty.
```

--------------------------------

### Membuat Presentasi Kosong dengan Slides API

Source: https://developers.google.com/workspace/slides/api/guides/presentations_hl=id

Contoh ini menunjukkan cara membuat presentasi kosong menggunakan metode `create` dari Slides API. Presentasi ini dibuat dengan judul yang ditentukan. Metode ini mengembalikan objek presentasi yang dibuat, termasuk ID presentasi.

```javascript
/**
 * Creates a presentation
 * @returns {*} the created presentation
 */
function createPresentation() {
  try {
    const presentation = Slides.Presentations.create({
      title: title
    });
    console.log('Created presentation with ID: %s', presentation.presentationId);

    return presentation;
  } catch (err) {
    // TODO (Developer) - Handle exception
    console.log('Failed with error: %s', err.error);
  }
};
```

```go
// Create a presentation and request a PresentationId.
p := &slides.Presentation{
	Title: "Title",
}
presentation, err := slidesService.Presentations.Create(p).Fields(
	"presentationId",
).Do()
if err != nil {
	log.Fatalf("Unable to create presentation. %v", err)
}
fmt.Printf("Created presentation with ID: %s", presentation.PresentationId)
```

```java
import com.google.api.client.http.HttpRequestInitializer;
import com.google.api.client.http.javanet.NetHttpTransport;
import com.google.api.client.json.gson.GsonFactory;
import com.google.api.services.slides.v1.Slides;
import com.google.api.services.slides.v1.SlidesScopes;
import com.google.api.services.slides.v1.model.Presentation;
import com.google.auth.http.HttpCredentialsAdapter;
import com.google.auth.oauth2.GoogleCredentials;

import java.io.IOException;
import java.util.Collections;

/* Class to demonstrate the use of Slides Create Presentation API */
public class CreatePresentation {
  /**
   * Creates a new presentation.
   *
   * @param title - the name of the presentation to be created
   * @return presentation id
   * @throws IOException - if credentials file not found.
   */
  public static String createPresentation(String title) throws IOException {
        /* Load pre-authorized user credentials from the environment.
           TODO(developer) - See https://developers.google.com/identity for
            guides on implementing OAuth2 for your application. */
    GoogleCredentials credentials = GoogleCredentials.getApplicationDefault()
        .createScoped(Collections.singleton(SlidesScopes.PRESENTATIONS));
    HttpRequestInitializer requestInitializer = new HttpCredentialsAdapter(
        credentials);

    // Create the slides API client
    Slides service = new Slides.Builder(new NetHttpTransport(),
        GsonFactory.getDefaultInstance(),
        requestInitializer)
        .setApplicationName("Slides samples")
        .build();

    // Creates a blank presentation with a specified title.
    Presentation presentation = new Presentation()
        .setTitle(title);
    presentation = service.presentations().create(presentation)
        .setFields("presentationId")
        .execute();
    // Prints the newly created presentation id.
    System.out.println("Created presentation with ID: " + presentation.getPresentationId());
    return presentation.getPresentationId();
  }
}
```

```javascript
function createPresentation(title, callback) {
  try {
    gapi.client.slides.presentations.create({
      title: title,
    }).then((response) => {
      console.log(`Created presentation with ID: ${response.result.presentationId}`);
      if (callback) callback(response);
    });
  } catch (err) {
    document.getElementById('content').innerText = err.message;
    return;
  }
}
```

```javascript
import {GoogleAuth} from 'google-auth-library';
import {google} from 'googleapis';

/**
 * Creates a new Google Slides presentation.
 * @param {string} title The title for the new presentation.
 * @return {Promise<object>} The created presentation.
 */
async function createPresentation(title) {
  // Authenticate with Google and get an authorized client.
  const auth = new GoogleAuth({
    scopes: 'https://www.googleapis.com/auth/presentations',
  });

  // Create a new Slides API client.
  const service = google.slides({version: 'v1', auth});

  // Create a new presentation with the specified title.
  const presentation = await service.presentations.create({
    title,
  });

  // Log the ID of the new presentation.
  console.log(
    `Created presentation with ID: ${presentation.data.presentationId}`,
  );
  return presentation;
}
```

```php
<?php
use Google\Client;
use Google\Service\Drive;
use Google\Service\Slides;
use Google\Service\Slides\Request;

function createPresentation($title)
{
    /* Load pre-authorized user credentials from the environment.
       TODO(developer) - See https://developers.google.com/identity for
```

--------------------------------

### Add Image to Slide

Source: https://developers.google.com/workspace/slides/api/samples/writing_hl=id

Demonstrates how to add an image from a URL to a slide using the `presentations.batchUpdate` method with a `CreateImageRequest`.

```APIDOC
## Add Image to Slide

### Description
Adds an image from a specified URL to a slide at a given position and size using the `presentations.batchUpdate` method with a `CreateImageRequest`.

### Method
`POST`

### Endpoint
`https://slides.googleapis.com/v1/presentations/{PRESENTATION_ID}:batchUpdate`

### Parameters
#### Path Parameters
- **PRESENTATION_ID** (string) - Required - The ID of the presentation.

#### Query Parameters
None

#### Request Body
- **requests** (array) - Required - A list of requests to be executed in the batch update.
  - **createImage** (object) - Request to create a new image.
    - **url** (string) - Required - The URL of the image to be added.
    - **elementProperties** (object) - Properties of the image element.
      - **pageObjectId** (string) - Required - The ID of the page where the image will be created.
      - **size** (object) - The size of the image.
        - **width** (object) - Required - The width of the image.
          - **magnitude** (number) - Required - The magnitude of the width.
          - **unit** (string) - Required - The unit of the width (e.g., `PT`).
        - **height** (object) - Required - The height of the image.
          - **magnitude** (number) - Required - The magnitude of the height.
          - **unit** (string) - Required - The unit of the height (e.g., `PT`).
      - **transform** (object) - The transformation of the image.
        - **scaleX** (number) - Required - The X scale factor.
        - **scaleY** (number) - Required - The Y scale factor.
        - **translateX** (number) - Required - The X translation value.
        - **translateY** (number) - Required - The Y translation value.
        - **unit** (string) - Required - The unit for transformations (e.g., `PT`).

### Request Example
```json
{
  "requests": [
    {
      "createImage": {
        "url": "IMAGE_URL",
        "elementProperties": {
          "pageObjectId": "PAGE_ID",
          "size": {
            "width": {
              "magnitude": 30,
              "unit": "PT"
            },
            "height": {
              "magnitude": 30,
              "unit": "PT"
            }
          },
          "transform": {
            "scaleX": 1,
            "scaleY": 1,
            "translateX": 200,
            "translateY": 100,
            "unit": "PT"
          }
        }
      }
    }
  ]
}
```

### Response
#### Success Response (200)
- **updateResults** (array) - A list of results for each update operation.

#### Response Example
```json
{
  "updateResults": [
    {}
  ]
}
```
```

--------------------------------

### Creating a Presentation

Source: https://developers.google.com/workspace/slides/api/samples/slides

This sample demonstrates how to create a new Google Slides presentation using the API. It covers setting up the basic structure and adding initial content.

```APIDOC
## POST /v1/presentations

### Description
Creates a new presentation. The initial values for the presentation are merged with the default values.

### Method
POST

### Endpoint
`https://slides.googleapis.com/v1/presentations`

### Parameters
#### Query Parameters
- **fields** (string) - Optional - Selector specifying which fields to include in a partial response.

#### Request Body
- **presentation** (object) - Required - The presentation to create.
  - **title** (string) - Required - The title of the presentation.

### Request Example
```json
{
  "presentation": {
    "title": "My New Presentation"
  }
}
```

### Response
#### Success Response (200)
- **presentationId** (string) - The ID of the newly created presentation.
- **presentation** (object) - The created presentation.

#### Response Example
```json
{
  "presentationId": "12345abcdefg",
  "presentation": {
    "title": "My New Presentation"
  }
}
```
```

--------------------------------

### GET /v1/presentations/{presentationId}/pages/{pageObjectId}/thumbnail

Source: https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations.pages/getThumbnail_hl=tr

Generates and returns the thumbnail of the latest version of the specified page in a presentation. This request is considered a quota expensive read request.

```APIDOC
## GET /v1/presentations/{presentationId}/pages/{pageObjectId}/thumbnail

### Description
Generates and returns the thumbnail of the latest version of the specified page in a presentation. This request is considered a quota expensive read request.

### Method
GET

### Endpoint
`https://slides.googleapis.com/v1/presentations/{presentationId}/pages/{pageObjectId}/thumbnail`

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to retrieve.
- **pageObjectId** (string) - Required - The object ID of the page whose thumbnail is to be retrieved.

#### Query Parameters
- **thumbnailProperties** (object) - Optional - The properties of the thumbnail.

### Request Body
This endpoint does not accept a request body.

### Response
#### Success Response (200)
- **width** (integer) - The positive width of the thumbnail in pixels.
- **height** (integer) - The positive height of the thumbnail in pixels.
- **contentUrl** (string) - The content URL of the thumbnail. The default expiration time for the image URL is 30 minutes. Any user with the URL can access the image as the original requester. Access to the image may be lost if the presentation's sharing settings change. The MIME type of the thumbnail file must be the same as specified in `GetPageThumbnailRequest`.

#### Response Example
```json
{
  "width": 1280,
  "height": 720,
  "contentUrl": "https://www.googleapis.com/v1/pages/thumbnail/example"
}
```

### Authorization Scopes
- `https://www.googleapis.com/auth/drive`
- `https://www.googleapis.com/auth/drive.file`
- `https://www.googleapis.com/auth/drive.readonly`
- `https://www.googleapis.com/auth/presentations`
- `https://www.googleapis.com/auth/presentations.readonly`
```

--------------------------------

### Range Definition for Text or Elements

Source: https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations/request_hl=zh-cn

Defines a contiguous range within an indexed collection, such as characters in text. It includes start and end indices and a type to specify how the range is interpreted (fixed, from start, or all).

```json
{
  "startIndex": integer,
  "endIndex": integer,
  "type": enum (Type)
}
```

--------------------------------

### Get Page API

Source: https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations.pages/getThumbnail

Retrieves a specific page from a presentation.

```APIDOC
## GET /v1/presentations/{presentationId}/pages/{pageObjectId}

### Description
Retrieves the details of a specific page within a Google Slides presentation.

### Method
GET

### Endpoint
`/v1/presentations/{presentationId}/pages/{pageObjectId}`

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation.
- **pageObjectId** (string) - Required - The ID of the page to retrieve.

### Response
#### Success Response (200)
- **objectId** (string) - The unique ID of the page.
- **pageProperties** (object) - Properties of the page.

#### Response Example
```json
{
  "objectId": "page12345",
  "pageProperties": {
    "pageType": "NORMAL"
  }
}
```
```

--------------------------------

### HTTP Request for Get Thumbnail

Source: https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations.pages/getThumbnail_hl=ja

This is the basic HTTP GET request structure to retrieve a thumbnail for a specific page in a Google Slides presentation. It requires the presentation ID and the page object ID as path parameters.

```http
GET https://slides.googleapis.com/v1/presentations/{presentationId}/pages/{pageObjectId}/thumbnail
```

--------------------------------

### Log Fatal Error in Go

Source: https://developers.google.com/workspace/slides/api/quickstart/go_hl=ru

Logs a fatal error message with an error detail. This is typically used to halt execution when a critical error occurs, such as failing to retrieve a Slides client or presentation data. It requires the 'log' package.

```go
log.Fatalf("Unable to retrieve Slides client: %v", err)
```

```go
log.Fatalf("Unable to retrieve data from presentation: %v", err)
```

--------------------------------

### GET /v1/presentations/{presentationId}/pages

Source: https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations.pages/get

Lists all pages within a presentation.

```APIDOC
## GET /v1/presentations/{presentationId}/pages

### Description
Lists all the pages within the specified presentation.

### Method
GET

### Endpoint
`/v1/presentations/{presentationId}/pages`

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation whose pages are to be listed.

### Response
#### Success Response (200)
- **presentationId** (string) - The ID of the presentation.
- **pages** (array) - A list of pages in the presentation.

#### Response Example
```json
{
  "presentationId": "presentationIdABC",
  "pages": [
    {
      "objectId": "slide1ObjectId1",
      "pageType": "SLIDE",
      "slideProperties": {
        "slideLayoutReference": {
          "slideLayoutReferenceType": "MASTER"
        }
      }
    },
    {
      "objectId": "slide2ObjectId2",
      "pageType": "SLIDE",
      "slideProperties": {
        "slideLayoutReference": {
          "slideLayoutReferenceType": "MASTER"
        }
      }
    }
  ]
}
```
```

--------------------------------

### Google Slides API Programming Tutorials

Source: https://developers.google.com/workspace/slides/api/samples_hl=fr

Learn how to use the Google Slides API as a custom presentation tool to analyze common software licenses. This tutorial covers querying open-source code on GitHub using BigQuery and creating a presentation with the Slides API.

```APIDOC
## Google Slides API Programming Tutorial

### Description
This tutorial teaches you to use the Google Slides API to analyze software licenses by querying GitHub data with BigQuery and presenting the results.

### Method
N/A (Tutorial description)

### Endpoint
N/A (Tutorial description)

### Parameters
N/A

### Request Example
N/A

### Response
N/A

### Further Information
[https://developers.google.com/slides/api/samples/programming-tutorials](https://developers.google.com/slides/api/samples/programming-tutorials)
```

--------------------------------

### GET /presentations

Source: https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations_hl=id

Retrieves a presentation by its ID.

```APIDOC
## GET /presentations/{presentationId}

### Description
Retrieves a specific presentation by its unique ID.

### Method
GET

### Endpoint
`/presentations/{presentationId}`

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to retrieve.

### Response
#### Success Response (200)
- **presentationId** (string) - The ID of the presentation.
- **pageSize** (object) - The dimensions of the pages in the presentation.
- **slides** (array) - The slides in the presentation.
- **title** (string) - The title of the presentation.
- **masters** (array) - The master slides in the presentation.
- **layouts** (array) - The layout slides in the presentation.
- **locale** (string) - The IETF BCP 47 language tag of the presentation.
- **revisionId** (string) - The presentation's revision ID.
- **notesMaster** (object) - The notes master slide of the presentation.

#### Response Example
```json
{
  "presentationId": "1_abc123def456",
  "title": "My Presentation",
  "locale": "en-US",
  "revisionId": "abcdef123456"
}
```
```

--------------------------------

### Create a Google Slides Presentation using HTTP

Source: https://developers.google.com/workspace/slides/api/samples/presentation_hl=fr

This snippet demonstrates how to create a new, empty Google Slides presentation file using an HTTP POST request to the Google Slides API. The presentation is given a specified title. This operation is straightforward and does not require complex parameters beyond the presentation title.

```HTTP
POST https://slides.googleapis.com/v1/presentations
{
  "title": "My New Presentation"
}
```

--------------------------------

### Initiate Slides API Authorization Flow (JavaScript)

Source: https://developers.google.com/workspace/slides/api/quickstart/java_hl=ru

This JavaScript snippet shows how to initiate the authorization flow for the Slides API. It creates an instance of AuthorizationCodeInstalledApp and calls the authorize method to get user consent, returning the authorized service.

```javascript
return new AuthorizationCodeInstalledApp(flow, receiver).authorize("user");
```

--------------------------------

### Get a Presentation - Google Slides API

Source: https://developers.google.com/workspace/slides/api/reference/rest_hl=fr

This method retrieves the latest version of a specified Google Slides presentation. It uses a GET request to the `/v1/presentations/{presentationId}` endpoint. This is useful for reading presentation content.

```HTTP
GET /v1/presentations/{presentationId}
Host: slides.googleapis.com
```

--------------------------------

### Sample Applications: Markdown to Slides CLI

Source: https://developers.google.com/workspace/slides/api/samples_hl=tr

The Markdown to Slides command-line tool allows you to generate slide decks from Markdown files.

```APIDOC
## Sample Applications

### Markdown to Slides CLI

**Description:**
The Markdown to Slides command-line tool allows you to generate slide decks from Markdown files. You can use this code to explore the Slides API or fork the repository and modify the code to provide Slides output to your JavaScript application.
```

--------------------------------

### Encode Token to JSON File (Go)

Source: https://developers.google.com/workspace/slides/api/quickstart/go_hl=ru

This Go snippet shows how to encode a token object into JSON format and write it to a file named 'token.json'. It uses the standard library's encoding/json package. This is typically used after obtaining an OAuth token to persist it for future use.

```go
import (
	"encoding/json"
	"os"
)

// Assume 'token' is an object of a type that can be marshalled to JSON
// Assume 'f' is an *os.File opened for writing

json.NewEncoder(f).Encode(token)
```

--------------------------------

### Google Slides API Overview

Source: https://developers.google.com/workspace/slides/api/guides/overview

The Google Slides API provides methods to get and update elements within a presentation. The primary method for creating and updating content is `batchUpdate`.

```APIDOC
## Overview of the Google Slides API

### Description
The Google Slides API allows applications to create and modify Google Slides presentations. It's particularly useful for generating presentations automatically from data, combining it with templates.

### Key Concepts
- **Presentations**: The main document, identified by a unique `presentationId`.
- **Pages**: Consist of Masters, Layouts, Slides, Notes, and Notes masters.
- **Page Elements**: Visual components on pages, including Groups, Shapes, and more.

### Core Method: `batchUpdate`

The `batchUpdate` method is central to modifying presentations. It accepts a list of `Request` objects to perform various operations such as:
- Creating slides
- Adding elements (shapes, tables, text boxes)
- Inserting, modifying, and removing text
- Applying transforms to elements
- Reordering slides

### Getting the Presentation ID

The `presentationId` can be extracted from the presentation URL:

```
https://docs.google.com/presentation/d/<presentationId>/edit
```

A regular expression to extract the ID is: `/presentation/d/([a-zA-Z0-9-_]+)`

### Pages

- **Masters**: Define default styles and elements for slides using them.
- **Layouts**: Templates for arranging page elements on slides.
- **Slides**: Contain the content presented to the audience.
- **Notes**: For speaker notes, with a modifiable text shape.
- **Notes Masters**: Define styles for notes pages (read-only in API).

### Page Elements

- **Group**: A collection of page elements treated as a single unit.
- **Shape**: Basic visual objects like rectangles, ellipses, and text boxes.
```

--------------------------------

### Create a Presentation in Google Slides (Java)

Source: https://developers.google.com/workspace/slides/api/guides/presentations

This Java code snippet illustrates how to initialize the Google Slides API client and set up necessary credentials for authentication. It imports required classes from the Google API client and auth libraries. This is a foundational part of creating a presentation.

```Java
import com.google.api.client.http.HttpRequestInitializer;
import com.google.api.client.http.javanet.NetHttpTransport;
import com.google.api.client.json.gson.GsonFactory;
import com.google.api.services.slides.v1.Slides;
import com.google.api.services.slides.v1.SlidesScopes;
import com.google.api.services.slides.v1.model.Presentation;
import com.google.auth.http.HttpCredentialsAdapter;
import com.google.auth.oauth2.GoogleCredentials;

```

--------------------------------

### Markdown to Slides CLI Tool

Source: https://developers.google.com/workspace/slides/api/samples_hl=pl

A command-line tool that generates presentations from Markdown files. This can be used to explore the Slides API or be forked to serve Google Slides output in a JavaScript application.

```bash
npx @google-ide/markdown-to-slides input.md --output output.pptx
```

--------------------------------

### Create Slide

Source: https://developers.google.com/workspace/slides/api/guides/create-slide_hl=es

This section details how to create a new slide in a Google Slides presentation. It outlines the necessary parameters, request body structure, and provides examples for both Python and Ruby.

```APIDOC
## POST /v1/presentations/{presentationId}:batchUpdate

### Description
Creates a new slide in the specified presentation with a predefined layout.

### Method
POST

### Endpoint
/v1/presentations/{presentationId}:batchUpdate

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to which the slide will be added.

#### Query Parameters
None

#### Request Body
- **requests** (array) - Required - An array of requests to perform. For creating a slide, this array will contain one `createSlide` object.
  - **createSlide** (object) - Required - Defines the properties of the slide to be created.
    - **objectId** (string) - Required - The ID to assign to the newly created slide.
    - **insertionIndex** (string) - Required - The index at which to insert the new slide. For example, "1" inserts the slide as the second slide.
    - **slideLayoutReference** (object) - Required - Specifies the layout for the new slide.
      - **predefinedLayout** (string) - Required - The name of the predefined slide layout (e.g., "TITLE_AND_TWO_COLUMNS").

### Request Example (Python)
```python
{
  "requests": [
    {
      "createSlide": {
        "objectId": "YOUR_SLIDE_ID",
        "insertionIndex": "1",
        "slideLayoutReference": {
          "predefinedLayout": "TITLE_AND_TWO_COLUMNS"
        }
      }
    }
  ]
}
```

### Request Example (Ruby)
```ruby
{
  requests: [
    {
      create_slide: {
        object_id_prop: "YOUR_SLIDE_ID",
        insertion_index: '1',
        slide_layout_reference: {
          predefined_layout: 'TITLE_AND_TWO_COLUMNS'
        }
      }
    }
  ]
}
```

### Response
#### Success Response (200)
- **replies** (array) - An array containing the results of each request. The first element will contain the result of the `createSlide` request.
  - **createSlide** (object) - Contains information about the newly created slide.
    - **objectId** (string) - The ID of the created slide.

#### Response Example
```json
{
  "replies": [
    {
      "createSlide": {
        "objectId": "YOUR_SLIDE_ID"
      }
    }
  ]
}
```

### Error Handling
- **HttpError** - If an error occurs during the API call, an `HttpError` will be raised and printed.

```

--------------------------------

### Exponential Backoff Algorithm Example

Source: https://developers.google.com/workspace/slides/api/limits_hl=vi

This example demonstrates the exponential backoff algorithm for retrying API requests. It increases the wait time exponentially between retries, up to a maximum backoff time, with a random delay added to prevent synchronized retries. This is a common strategy for handling network errors and rate limiting in client applications.

```pseudocode
1. Send request to Google Slides API.
2. If request fails, wait 1 + random_number_milliseconds and retry.
3. If request fails, wait 2 + random_number_milliseconds and retry.
4. If request fails, wait 4 + random_number_milliseconds and retry.
5. Continue this pattern, up to a maximum of `maximum_backoff` retries.

Wait time formula: min(((2^n) + random_number_milliseconds), maximum_backoff)
Where 'n' increases with each retry.
`random_number_milliseconds` is a small random number (e.g., < 1000ms) to avoid synchronized retries.
`maximum_backoff` is a defined maximum wait time (e.g., 32 or 64 seconds).
```

--------------------------------

### List Presentation Files

Source: https://developers.google.com/workspace/slides/api/samples/presentation_hl=pt-br

This section explains how to list presentation files stored in Google Drive using the Drive API. It demonstrates how to filter for presentation MIME types and specify the fields to be returned.

```APIDOC
## GET /drive/v3/files

### Description
Retrieves a list of presentation files from Google Drive. This method utilizes the Google Drive API to find files with the presentation MIME type.

### Method
GET

### Endpoint
https://www.googleapis.com/drive/v3/files

### Parameters
#### Query Parameters
- **q** (string) - Required - A query string to filter files. Use "mimeType=application/vnd.google-apps.presentation" to get only presentations.
- **fields** (string) - Required - Specifies which fields to return in the response. Use "files(id,name,webViewLink)" to get the file ID, name, and a link to open the file.

### Request Example
```
GET https://www.googleapis.com/drive/v3/files?q="mimeType=application/vnd.google-apps.presentation"&fields=files(id,name,webViewLink)
```

### Response
#### Success Response (200)
- **files** (array) - A list of presentation files.
  - **id** (string) - The unique identifier for the file.
  - **name** (string) - The name of the file.
  - **webViewLink** (string) - A URL to open the file in Google Slides.

#### Response Example
```json
{
  "files": [
    {
     "id": "abcdefghijklmnopqrstuvwxyz0123456789",
     "name": "Project Vision",
     "webViewLink": "https://docs.google.com/a/google.com/presentation/d/abcdefghijklmnopqrstuvwxyz0123456789/edit?usp=drivesdk"
    },
    {
     "id": "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789",
     "name": "Untitled Presentation",
     "webViewLink": "https://docs.google.com/a/google.com/presentation/d/ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789/edit?usp=drivesdk"
    }
  ]
}
```
```

--------------------------------

### Page.ParagraphMarker

Source: https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations.pages/text

Details the ParagraphMarker, which signifies the start of a new paragraph in the Google Slides API.

```APIDOC
## Page.ParagraphMarker

### Description
A TextElement kind that represents the beginning of a new paragraph.

### Schema Representation
```json
{
  "style": {
    object (ParagraphStyle)
  },
  "bullet": {
    object (Bullet)
  }
}
```

### Fields

- **style** (object) - The paragraph's style.
- **bullet** (object) - The paragraph's bullet style.
```

--------------------------------

### List Existing Presentation Files

Source: https://developers.google.com/workspace/slides/api/samples/presentation_hl=fr

This section explains how to list existing presentation files stored in Google Drive. It utilizes the Google Drive API's `files.list` method and specifies the MIME type for presentations.

```APIDOC
## GET /drive/v3/files

### Description
Retrieves a list of presentation files from Google Drive, including their ID, name, and a link to open them. This method uses the Google Drive API.

### Method
GET

### Endpoint
https://www.googleapis.com/drive/v3/files

### Query Parameters
- **q** (string) - Required - A query to filter files. Use 'mimeType=application/vnd.google-apps.presentation' to list presentations.
- **fields** (string) - Required - Specifies the fields to return. Use 'files(id,name,webViewLink)' for presentation details.

### Request Example
```
GET https://www.googleapis.com/drive/v3/files?q="mimeType=application/vnd.google-apps.presentation"&fields=files(id,name,webViewLink)
```

### Response
#### Success Response (200)
- **files** (array) - An array of file objects, each containing:
  - **id** (string) - The unique identifier of the presentation file.
  - **name** (string) - The name of the presentation file.
  - **webViewLink** (string) - A URL to open the presentation file in Google Slides.

#### Response Example
```json
{
 "files": [
    {
     "id": "abcdefghijklmnopqrstuvwxyz0123456789",
     "name": "Project Vision",
     "webViewLink": "https://docs.google.com/a/google.com/presentation/d/abcdefghijklmnopqrstuvwxyz0123456789/edit?usp=drivesdk"
    },
    {
     "id": "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789",
     "name": "Untitled Presentation",
     "webViewLink": "https://docs.google.com/a/google.com/presentation/d/ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789/edit?usp=drivesdk"
    }
  ]
}
```
```

--------------------------------

### Limits, Authorizations, and Dependencies

Source: https://developers.google.com/workspace/slides/api/guides/batch_hl=tr

Understand the constraints and considerations when using batch updates, including how requests are counted towards usage limits, single authorization for the entire batch, and the sequential processing of sub-requests.

```APIDOC
## Limits, Authorizations, and Dependencies

Here is a list of other items to consider when using batch updates:

* Each batch request, including all sub-requests, counts as a single API request against your usage limit.
* Batch requests are authenticated once. This single authentication applies to all batch update objects in the request.
* The server processes sub-requests in the order they appear in the batch request. Subsequent sub-requests may depend on operations performed during previous sub-requests. For example, users can add text to an existing document and format that text in the same batch request.
```

--------------------------------

### List Slides and Elements in Node.js

Source: https://developers.google.com/workspace/slides/api/quickstart/nodejs

This Node.js snippet iterates through slides and logs the number of page elements in each. It uses optional chaining and nullish coalescing for safe access to nested properties. This code requires the google-api-nodejs-client library.

```javascript
const {GoogleAuth} = require('google-auth-library');
const slides = require('@googleapis/slides');

async function listSlides() {
  const auth = new GoogleAuth({
    scopes: 'https://www.googleapis.com/auth/presentations.readonly',
  });
  const client = await auth.getClient();
  const slidesService = slides({version: 'v1', auth: client});

  const presentationId = 'YOUR_PRESENTATION_ID'; // Replace with your presentation ID

  try {
    const response = await slidesService.presentations.get({
      presentationId: presentationId,
    });
    const result = response.data;

    (result.slides ?? []).forEach((slide, i) => {
      console.log(
        `- Slide #${i + 1} contains ${slide?.pageElements?.length ?? 0} elements.`, 
      );
    });
  } catch (err) {
    console.error('The API returned an error:', err);
  }
}

listSlides();
```

--------------------------------

### Authorize Credentials for a Web Application

Source: https://developers.google.com/workspace/slides/api/quickstart/javascript

This section details the process of creating OAuth 2.0 Client IDs to authenticate end users and access their data. It covers selecting the application type as 'Web application' and adding authorized URIs.

```APIDOC
## Authorize credentials for a web application

To authenticate end users and access user data in your app, you need to create one or more OAuth 2.0 Client IDs. A client ID is used to identify a single app to Google's OAuth servers. If your app runs on multiple platforms, you must create a separate client ID for each platform.

### Steps:
1. In the Google Cloud console, navigate to **Google Auth platform** > **Clients**.
2. Click **Create Client**.
3. Select **Application type** > **Web application**.
4. Enter a name for the credential in the **Name** field.
5. Add authorized URIs:
   - For Client-side apps (JavaScript): Under **Authorized JavaScript origins**, click **Add URI** and enter a URI.
   - For Server-side apps (Java, Python, and more): Under **Authorized redirect URIs**, click **Add URI** and enter an endpoint URI.
6. Click **Create**.

Note the Client ID. Client secrets are not used for Web applications.
```

--------------------------------

### Google Slides API Samples

Source: https://developers.google.com/workspace/slides/api/guides/merge

Explore code samples to learn how to implement features using the Google Slides API.

```APIDOC
## Google Slides API Samples

### Description
Collection of code samples demonstrating various functionalities and use cases of the Google Slides API.

### Method
All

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

### Adicionar biblioteca cliente Java (Gradle) ao projeto

Source: https://developers.google.com/workspace/slides/api/guides/libraries_hl=pt-br

Instrução Gradle para adicionar a biblioteca de cliente da API do Google para Java ao seu projeto. Verifique o Repositório Central Maven para todas as versões disponíveis.

```gradle
implementation 'com.google.apis:google-api-services-slides:v1-rev20231002-2.0.0'
```

--------------------------------

### Create Presentation Template (Slides & Drive APIs)

Source: https://developers.google.com/workspace/slides/api/guides/merge

This process describes how to create and prepare a presentation template using service accounts. It involves creating the base presentation with the Slides API, and then updating permissions using the Drive API to allow recipients read access and authors write access. This ensures proper management and sharing of reusable presentation structures.

```JSON
# Step 1: Create a presentation using Slides API
# Use application credentials (service account)
# POST https://slides.googleapis.com/v1/presentations
{
  "title": "My Template Presentation"
}

# Step 2 & 3: Update permissions using Drive API
# Use application credentials (service account)
# POST https://www.googleapis.com/drive/v3/files/{presentationId}/permissions
{
  "type": "user",
  "role": "reader",
  "emailAddress": "recipient@example.com"
}

# POST https://www.googleapis.com/drive/v3/files/{presentationId}/permissions
{
  "type": "user",
  "role": "writer",
  "emailAddress": "author@example.com"
}

# Step 4: Edit the template as required using Slides API
```

--------------------------------

### POST /v1/presentations

Source: https://developers.google.com/workspace/slides/api/reference/rest/v1/Unit

Creates a new presentation.

```APIDOC
## POST /v1/presentations

### Description
Creates a new presentation.

### Method
POST

### Endpoint
/v1/presentations

### Parameters
#### Request Body
- **title** (string) - Required - The title of the new presentation.
- **slides** (array) - Optional - A list of initial slides for the presentation.

### Request Example
```json
{
  "title": "My New Presentation",
  "slides": [
    {
      "pageProperties": {
        "pageType": "SLIDE"
      }
    }
  ]
}
```

### Response
#### Success Response (200)
- **presentationId** (string) - The ID of the newly created presentation.
- **presentationName** (string) - The title of the new presentation.

#### Response Example
```json
{
  "presentationId": "new-presentation-id",
  "presentationName": "My New Presentation"
}
```
```

--------------------------------

### Configure OAuth Consent Screen

Source: https://developers.google.com/workspace/slides/api/quickstart/nodejs_hl=he

If you are using this quickstart in a new Google Cloud project, you need to configure the OAuth consent screen. If you have already completed this step for your Cloud project, you can skip to the next section.

```APIDOC
## Configure OAuth Consent Screen

### Description
If you are using this quickstart in a new Google Cloud project, you need to configure the OAuth consent screen. If you have already completed this step for your Cloud project, you can skip to the next section.

### Method
Navigate to Google Cloud Console

### Steps
1. Go to the **Google Auth platform** > **Branding** page.
2. If the Google Auth platform is not configured yet, click **Get Started**.
   a. In the **App Information** section, enter an **App name** for your application.
   b. In the **User support email** section, select an email address for support.
   c. Click **Next**.
   d. In the **Audience** section, select **Internal**.
   e. Click **Next**.
   f. In the **Contact Information** section, enter an **email address** for notifications about changes to your project.
   g. Click **Next**.
   h. In the **Finish** section, review the Google API Services: User Data Policy and check the box if you agree.
   i. Click **Continue**.
   j. Click **Create**.
3. You can skip adding scopes for now. For applications used outside your Google Workspace organization, you will need to change the **User type** to **External** and add the scopes your application requires. For more information, see the full guide on configuring OAuth consent. [Link to full guide]
```

--------------------------------

### Create and Edit Tables using Google Slides API

Source: https://developers.google.com/workspace/slides/api/samples_hl=de

Explains how to create and edit tables within a Google Slides presentation using the Slides API. This involves defining the table structure, dimensions, and populating cells with data.

```HTTP
POST https://slides.googleapis.com/v1/presentations/PRESENTATION_ID:batchUpdate
{
  "requests": [
    {
      "createTable": {
        "objectId": "YOUR_TABLE_OBJECT_ID",
        "elementProperties": {
          "pageObjectId": "YOUR_SLIDE_OBJECT_ID",
          "size": {
            "height": {
              "magnitude": 150,
              "unit": "PT"
            },
            "width": {
              "magnitude": 300,
              "unit": "PT"
            }
          },
          "transform": {
            "scaleX": 1,
            "scaleY": 1,
            "translateX": 50,
            "translateY": 50,
            "unit": "PT"
          }
        },
        "rows": 3,
        "columns": 2
      }
    }
  ]
}
```

--------------------------------

### Google Slides API - Sample Application: Markdown to Slides

Source: https://developers.google.com/workspace/slides/api/samples

Utilize the "Markdown to Slides" command-line tool to generate slide decks directly from markdown files, offering a convenient way to explore and use the Slides API.

```APIDOC
## Markdown to Slides

### Description
The "Markdown to Slides" is a command-line tool that enables the generation of slide decks from markdown files. This tool serves as an excellent way to explore the capabilities of the Google Slides API. You can also fork the repository to modify the code and integrate Slides output into your JavaScript applications.

### Repository
[https://github.com/googleworkspace/md2googleslides](https://github.com/googleworkspace/md2googleslides)
```

--------------------------------

### GET /v1/presentations/{presentationId}

Source: https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations/request

Retrieves a presentation by its ID.

```APIDOC
## GET /v1/presentations/{presentationId}

### Description
Retrieves a presentation by its ID.

### Method
GET

### Endpoint
/v1/presentations/{presentationId}

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to retrieve.

#### Query Parameters
None

#### Request Body
None

### Request Example
(No request body for GET requests)

### Response
#### Success Response (200)
- **presentationId** (string) - The ID of the presentation.
- **presentationProperties** (object) - Properties of the presentation.
- **slides** (array) - The slides in the presentation.

#### Response Example
```json
{
  "presentationId": "retrieved-presentation-id",
  "presentationProperties": {
    "title": "Existing Presentation Title"
  },
  "slides": [
    // ... slide objects ...
  ]
}
```
```

--------------------------------

### Example of a Full Resource Response

Source: https://developers.google.com/workspace/slides/api/guides/performance_hl=zh-cn

This JSON structure represents a full response from an API, including all available fields. When not using the 'fields' parameter, the server returns the complete representation of the resource.

```json
{
  "kind": "demo",
  ...
  "items": [
  {
    "title": "First title",
    "comment": "First comment.",
    "characteristics": {
      "length": "short",
      "accuracy": "high",
      "followers": ["Jo", "Will"]
    },
    "status": "active",
    ...
  },
  {
    "title": "Second title",
    "comment": "Second comment.",
    "characteristics": {
      "length": "long",
      "accuracy": "medium"
      "followers": [ ]
    },
    "status": "pending",
    ...
  },
  ...
  ]
}
```

--------------------------------

### Get Page API

Source: https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations.pages/videos

Retrieves all information about a specific page in a Google Slides presentation.

```APIDOC
## GET /v1/presentations/{presentationId}/pages/{pageId}

### Description
Retrieves all information about a specific page, including its elements.

### Method
GET

### Endpoint
`/v1/presentations/{presentationId}/pages/{pageId}`

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation.
- **pageId** (string) - Required - The ID of the page to retrieve.

### Response
#### Success Response (200)
- **pageId** (string) - The ID of the page.
- **pageProperties** (object) - Properties of the page.
- **elements** (array) - A list of all elements on the page.

#### Response Example
```json
{
  "pageId": "string",
  "pageProperties": { ... },
  "elements": [
    { ... } // various element types like shapes, images, etc.
  ]
}
```
```

--------------------------------

### List Slides and Elements in a Presentation (JavaScript)

Source: https://developers.google.com/workspace/slides/api/quickstart/javascript

This JavaScript function retrieves a Google Slides presentation by its ID and then iterates through each slide to count and display the number of elements it contains. It utilizes the gapi client library for Google APIs. The output is displayed in an HTML element with the ID 'content'.

```javascript
async function listSlides() {
  let response;
  try {
    response = await gapi.client.slides.presentations.get({
      presentationId: '1EAYk18WDjIG-zp_0vLm3CsfQh_i8eXc67Jo2O9C6Vuc',
    });
  } catch (err) {
    document.getElementById('content').innerText = err.message;
    return;
  }
  const presentation = response.result;
  if (!presentation || !presentation.slides || presentation.slides.length == 0) {
    document.getElementById('content').innerText = 'No slides found.';
    return;
  }
  // Flatten to string to display
  const output = presentation.slides.reduce(
      (str, slide, index) => {
        const numElements = slide.pageElements.length;
        return `${str}- Slide #${index} contains ${numElements} elements\n`;
      },
      'Slides:\n');
  document.getElementById('content').innerText = output;
}
```

--------------------------------

### GET /v1/presentations/{presentationId}

Source: https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations.pages/get

Retrieves a presentation by its ID.

```APIDOC
## GET /v1/presentations/{presentationId}

### Description
Retrieves the presentation with the specified ID.

### Method
GET

### Endpoint
`/v1/presentations/{presentationId}`

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to retrieve.

### Response
#### Success Response (200)
- **presentationId** (string) - The ID of the presentation.
- **title** (string) - The title of the presentation.
- **slides** (array) - A list of slides in the presentation.

#### Response Example
```json
{
  "presentationId": "existingPresentationId456",
  "title": "Existing Presentation",
  "slides": [
    {
      "objectId": "slide1Id789",
      "pageType": "SLIDE",
      "slides": {
        "pageProperties": {
          "pageType": "SLIDE",
          "size": {
            "width": {
              "magnitude": 12800000,
              "unit": "EMU"
            },
            "height": {
              "magnitude": 7200000,
              "unit": "EMU"
            }
          }
        }
      }
    }
  ]
}
```
```

--------------------------------

### Print Number of Slides (Go)

Source: https://developers.google.com/workspace/slides/api/quickstart/go_hl=ru

This Go code snippet prints the total number of slides within a retrieved Google Slides presentation object. It assumes the 'presentation' object has already been fetched.

```go
fmt.Printf("The presentation contains %d slides:\n", len(presentation.Slides))
```

--------------------------------

### Batch Update Presentation (Go)

Source: https://developers.google.com/workspace/slides/api/guides/styling

This snippet demonstrates how to perform a batch update on a Google Slides presentation using the Go client library. It includes examples of updating text styles within a shape.

```APIDOC
## POST /v1/presentations/{presentationId}:batchUpdate

### Description
Executes a batch of requests to update a Google Slides presentation.

### Method
POST

### Endpoint
/v1/presentations/{presentationId}:batchUpdate

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to update.

#### Request Body
- **requests** (array) - Required - A list of requests to be executed.
  - Each request is an object that can contain one of the following:
    - **updateTextStyle** (object) - Updates the text style of a given shape.
      - **objectId** (string) - Required - The ID of the object to update.
      - **textRange** (object) - The range of text to style.
        - **type** (string) - The type of range (e.g., "FIXED_RANGE").
        - **startIndex** (integer) - The starting index of the range.
        - **endIndex** (integer) - The ending index of the range.
      - **style** (object) - The text style to apply.
        - **bold** (boolean) - Whether the text should be bold.
        - **italic** (boolean) - Whether the text should be italic.
        - **fontFamily** (string) - The font family of the text.
        - **fontSize** (object) - The font size of the text.
          - **magnitude** (number) - The magnitude of the font size.
          - **unit** (string) - The unit of the font size (e.g., "PT").
        - **foregroundColor** (object) - The foreground color of the text.
          - **opaqueColor** (object) - An opaque color.
            - **rgbColor** (object) - An RGB color.
              - **red** (number) - The red component (0-1).
              - **green** (number) - The green component (0-1).
              - **blue** (number) - The blue component (0-1).
        - **link** (object) - A hyperlink.
          - **url** (string) - The URL of the hyperlink.
      - **fields** (string) - A comma-separated list of fields to update.

### Request Example
```json
{
  "requests": [
    {
      "updateTextStyle": {
        "objectId": "shapeId",
        "textRange": {
          "type": "FIXED_RANGE",
          "startIndex": 0,
          "endIndex": 5
        },
        "style": {
          "bold": true,
          "italic": true
        },
        "fields": "bold,italic"
      }
    },
    {
      "updateTextStyle": {
        "objectId": "shapeId",
        "textRange": {
          "type": "FIXED_RANGE",
          "startIndex": 5,
          "endIndex": 10
        },
        "style": {
          "fontFamily": "Times New Roman",
          "fontSize": {
            "magnitude": 14.0,
            "unit": "PT"
          },
          "foregroundColor": {
            "opaqueColor": {
              "rgbColor": {
                "red": 0.0,
                "green": 0.0,
                "blue": 1.0
              }
            }
          }
        },
        "fields": "foregroundColor,fontFamily,fontSize"
      }
    },
    {
      "updateTextStyle": {
        "objectId": "shapeId",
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
```

### Response
#### Success Response (200)
- **presentationId** (string) - The ID of the presentation.
- **replies** (array) - The replies of the requests.
- **writeControl** (object) - The write control about the response.

#### Response Example
```json
{
  "presentationId": "your-presentation-id",
  "replies": [
    {},
    {},
    {}
  ],
  "writeControl": {}
}
```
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

### Initialize Google Slides API Client in Python

Source: https://developers.google.com/workspace/slides/api/guides/create-slide

This snippet shows the basic setup for using the Google Slides API with Python. It imports necessary libraries for authentication and building the service object. It's a foundational step before making any API requests.

```python
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
```

--------------------------------

### GET /v1/presentations/{presentationId}

Source: https://developers.google.com/workspace/slides/api/reference/rest/v1/Unit

Retrieves a presentation by its ID.

```APIDOC
## GET /v1/presentations/{presentationId}

### Description
Retrieves a presentation by its ID.

### Method
GET

### Endpoint
/v1/presentations/{presentationId}

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation to retrieve.

### Request Example
```json
{
  "presentationId": "existing-presentation-id"
}
```

### Response
#### Success Response (200)
- **presentationId** (string) - The ID of the presentation.
- **presentationName** (string) - The title of the presentation.
- **slides** (array) - A list of slides in the presentation.

#### Response Example
```json
{
  "presentationId": "existing-presentation-id",
  "presentationName": "My Existing Presentation",
  "slides": [
    {
      "objectId": "slide-1-id",
      "pageProperties": {
        "pageType": "SLIDE"
      }
    }
  ]
}
```
```

--------------------------------

### Get Thumbnail - Google Slides API

Source: https://developers.google.com/workspace/slides/api/reference/rest_hl=fr

This method generates a thumbnail for a specified page within a Google Slides presentation and returns a URL to the image. It uses a GET request to the `/v1/presentations/{presentationId}/pages/{pageObjectId}/thumbnail` endpoint.

```HTTP
GET /v1/presentations/{presentationId}/pages/{pageObjectId}/thumbnail
Host: slides.googleapis.com
```

--------------------------------

### GET /v1/presentations/{presentationId}/pages/{pageObjectId}/get

Source: https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations/response

Retrieves all information about a specific page.

```APIDOC
## GET /v1/presentations/{presentationId}/pages/{pageObjectId}/get

### Description
Retrieves all information about a specific page within a presentation. This includes all elements, properties, and layout details of the page.

### Method
GET

### Endpoint
`/v1/presentations/{presentationId}/pages/{pageObjectId}/get`

### Parameters
#### Path Parameters
- **presentationId** (string) - Required - The ID of the presentation.
- **pageObjectId** (string) - Required - The ID of the page to retrieve.

### Response
#### Success Response (200)
- **objectId** (string) - The object ID of the page.
- **pageProperties** (object) - Properties of the page.
- **layouts** (array) - List of layouts applied to the page.
- **pageElements** (array) - List of all elements on the page.

#### Response Example
```json
{
  "objectId": "page123",
  "pageProperties": {
    "pageType": "SLIDE"
  },
  "pageElements": [
    {
      "objectId": "shape456",
      "shapeType": "TEXT_BOX"
    }
  ]
}
```
```

--------------------------------

### Dimension and Unit Reference

Source: https://developers.google.com/workspace/slides/api/samples/writing

This section details the structure for defining dimensions, including height, width, and the associated unit (e.g., EMU, PT).

```APIDOC
## Dimension and Unit Structure

### Description
Defines the size of an object, including its magnitude and unit.

### Parameters
#### Request Body (Implicit)
- **height** (object) - Required - The dimensions of the page or page element.
  - **magnitude** (number) - Required - The numerical value of the dimension.
  - **unit** (string) - Required - The unit of the dimension (e.g., "EMU", "PT").

### Request Example
```json
{
  "height": {
    "magnitude": 1800000,
    "unit": "EMU"
  }
}
```

### Response
#### Success Response (200)
- **height** (object) - The dimensions of the page or page element.
  - **magnitude** (number) - The numerical value of the dimension.
  - **unit** (string) - The unit of the dimension.

#### Response Example
```json
{
  "height": {
    "magnitude": 1800000,
    "unit": "EMU"
  }
}
```
```

--------------------------------

### Create Presentation

Source: https://developers.google.com/workspace/slides/api/samples/presentation_hl=tr

This section demonstrates how to create a new, empty presentation titled 'My New Presentation' using the `presentations.create` method. It also mentions that empty presentations can be created via the Google Drive API's `files.create` method.

```APIDOC
## POST /v1/presentations

### Description
Creates a new, empty presentation.

### Method
POST

### Endpoint
https://slides.googleapis.com/v1/presentations

### Parameters
#### Request Body
- **title** (string) - Required - The title of the new presentation.

### Request Example
```json
{
  "title": "My New Presentation"
}
```

### Response
#### Success Response (200)
Returns the created presentation object, including its ID and title.

#### Response Example
```json
{
  "presentationId": "presentationId123",
  "title": "My New Presentation"
}
```
```

--------------------------------

### Understanding Transforms and Page Elements

Source: https://developers.google.com/workspace/slides/api/concepts/transforms_hl=hi

This section explains the core concepts of transforming page elements, including size, transform, and affine transformations.

```APIDOC
## Transforms and Page Elements

This guide explains the basic concepts used to transform (move, rotate, scale, and crop) page elements.

### Key Concepts
- **Size**: The ideal or default size of a page element.
- **Transform**: A 2D affine transformation matrix that determines the final visual appearance of an object after scaling.

### Using the Slides UI for Transformations
1. Create page elements using the Slides UI.
2. Scale these elements using the Slides UI.
3. Use the `get` method to retrieve the size and transformation of the elements.
```