# Data Model: AI Slides Agent

**Feature**: 001-slides-agent
**Date**: 2025-11-15
**Purpose**: Define data entities and schemas for the LangGraph-based Google Slides agent

## Overview

This document defines the key data structures used within the agent system. These are **internal representations** and Pydantic schemas used by the agent and tools, not database models (as the system uses file-based storage only).

---

## 1. AgentState

**Purpose**: Maintains conversational state across agent execution steps

**Schema**:
```python
from typing import Annotated, Sequence
from typing_extensions import TypedDict
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages

class AgentState(TypedDict):
    """
    State maintained throughout agent execution.
    Updated by tools and used by agent for decision-making.
    """
    # Conversation history (managed by LangGraph)
    messages: Annotated[Sequence[BaseMessage], add_messages]

    # Current presentation context (enables multi-step workflows)
    current_presentation_id: str | None

    # URL to access the current presentation
    current_presentation_url: str | None

    # Original user request for reference
    user_request: str
```

**Fields**:
- `messages`: Full LLM conversation history (LangGraph automatically appends to this)
- `current_presentation_id`: Google Slides presentation ID (set when presentation created/opened)
- `current_presentation_url`: Direct link to presentation in Google Slides web UI
- `user_request`: The user's original natural language instruction

**Lifecycle**:
- Created fresh for each user request (stateless across CLI invocations for MVP)
- Updated by tools when presentations are created or edited
- Read by agent to determine context for next actions

**Validation Rules**:
- `messages` must be a sequence of LangChain message objects
- `current_presentation_id` follows Google's ID format (alphanumeric string)
- `current_presentation_url` is a valid HTTPS URL when set

---

## 2. PresentationInfo

**Purpose**: Represents metadata about a Google Slides presentation

**Schema**:
```python
from pydantic import BaseModel, Field

class PresentationInfo(BaseModel):
    """
    Metadata about a Google Slides presentation.
    Returned by get_presentation_info tool.
    """
    presentation_id: str = Field(description="Unique Google Slides presentation ID")
    title: str = Field(description="Presentation title")
    url: str = Field(description="Direct link to presentation")
    page_count: int = Field(ge=0, description="Number of slides in presentation")
    slides: list['SlideInfo'] = Field(description="List of slides in presentation order")

class SlideInfo(BaseModel):
    """
    Metadata about a single slide within a presentation.
    """
    object_id: str = Field(description="Unique object ID for the slide")
    page_index: int = Field(ge=0, description="Zero-based position in presentation")
    layout: str = Field(description="Slide layout type (e.g., TITLE, BODY, BLANK)")
    elements: list[str] = Field(
        default=[],
        description="Object IDs of text boxes and shapes on the slide"
    )
```

**Relationships**:
- `PresentationInfo` contains multiple `SlideInfo` objects
- `SlideInfo.object_id` is used to reference slides in edit operations
- `SlideInfo.elements` references text boxes and shapes that can be edited

**Validation Rules**:
- `presentation_id` must be non-empty string
- `page_count` must match length of `slides` list
- `page_index` must be unique within a presentation and sequential (0, 1, 2, ...)
- `layout` must be one of Google Slides' predefined layout types

**Source**:
- Populated from Google Slides API `presentations.get` response
- Transformed from Google's JSON schema to Pydantic model

---

## 3. Tool Input Schemas

**Purpose**: Define input parameters for each LangGraph tool

### CreatePresentationInput

```python
class CreatePresentationInput(BaseModel):
    """Input for create_presentation tool"""
    title: str = Field(
        description="Title of the new presentation",
        min_length=1,
        max_length=200
    )
```

**Validation**:
- Title cannot be empty
- Title limited to 200 characters (Google Slides constraint)

---

### AddSlideInput

```python
class AddSlideInput(BaseModel):
    """Input for add_slide tool"""
    presentation_id: str = Field(description="Target presentation ID")
    insertion_index: int | None = Field(
        default=None,
        ge=0,
        description="Position to insert slide (0-based). If None, appends to end."
    )
    layout: str = Field(
        default="BLANK",
        description="Slide layout type (TITLE, BODY, SECTION_HEADER, BLANK, etc.)"
    )
```

**Validation**:
- `presentation_id` must reference an existing presentation
- `insertion_index` must be within valid range (0 to current slide count)
- `layout` should be a valid Google Slides layout (validated at runtime)

**Defaults**:
- `insertion_index=None` appends slide to end
- `layout="BLANK"` creates a blank slide by default

---

### InsertTextInput

```python
class InsertTextInput(BaseModel):
    """Input for insert_text tool"""
    presentation_id: str = Field(description="Target presentation ID")
    object_id: str = Field(description="Object ID of text box or shape to insert text into")
    text: str = Field(
        description="Text content to insert",
        min_length=1,
        max_length=10000
    )
    insertion_index: int = Field(
        default=0,
        ge=0,
        description="Character index to insert at (0 = start, for replacements)"
    )
```

**Validation**:
- `object_id` must reference a valid text box or shape in the presentation
- Text limited to 10,000 characters per insertion (practical limit)
- `insertion_index` must be within existing text length

---

### DeleteSlideInput

```python
class DeleteSlideInput(BaseModel):
    """Input for delete_slide tool"""
    presentation_id: str = Field(description="Target presentation ID")
    object_id: str = Field(description="Object ID of the slide to delete")
```

**Validation**:
- `object_id` must reference an existing slide in the presentation
- Cannot delete if presentation only has one slide (Google Slides constraint)

---

### GetPresentationInfoInput

```python
class GetPresentationInfoInput(BaseModel):
    """Input for get_presentation_info tool"""
    presentation_id: str = Field(description="Presentation ID to retrieve information for")
```

**Validation**:
- `presentation_id` must be a valid Google Slides ID format

---

## 4. Tool Output Schemas

**Purpose**: Define standardized output structures from tools

### ToolResult

```python
class ToolResult(BaseModel):
    """
    Standardized tool execution result.
    All tools return this structure for consistent error handling.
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
```

**Success Example**:
```json
{
    "success": true,
    "message": "Created presentation 'Climate Change'",
    "data": {
        "presentation_id": "1a2b3c4d5e",
        "url": "https://docs.google.com/presentation/d/1a2b3c4d5e"
    },
    "error": null,
    "error_code": null
}
```

**Error Example**:
```json
{
    "success": false,
    "message": "Failed to create presentation",
    "data": null,
    "error": "Authentication failed: Token expired",
    "error_code": "AUTH_FAILED"
}
```

**Error Codes**:
- `AUTH_FAILED`: OAuth token invalid or expired
- `RATE_LIMIT`: Google API quota exceeded
- `INVALID_REQUEST`: Malformed request (e.g., invalid object ID)
- `NOT_FOUND`: Presentation or slide not found
- `NETWORK_ERROR`: Network connectivity issue
- `UNKNOWN_ERROR`: Unexpected error

---

## 5. Credentials

**Purpose**: OAuth 2.0 authentication tokens

**Storage**: File-based (not a Pydantic model, managed by google-auth library)

**Files**:
- `credentials.json`: OAuth client ID and secret (from Google Cloud Console)
- `token.json`: Access token and refresh token (generated after user authorization)

**Structure** (for reference, not directly modeled):
```json
// credentials.json
{
    "installed": {
        "client_id": "...",
        "client_secret": "...",
        "redirect_uris": ["http://localhost"],
        "auth_uri": "https://accounts.google.com/o/oauth2/auth",
        "token_uri": "https://oauth2.googleapis.com/token"
    }
}

// token.json
{
    "token": "ya29...",
    "refresh_token": "1//...",
    "token_uri": "https://oauth2.googleapis.com/token",
    "client_id": "...",
    "client_secret": "...",
    "scopes": [
        "https://www.googleapis.com/auth/presentations",
        "https://www.googleapis.com/auth/drive.file"
    ],
    "expiry": "2025-11-15T12:00:00Z"
}
```

**Validation**:
- Both files must be present for agent to function
- `token.json` is auto-refreshed when access token expires
- Files must be gitignored for security

---

## Entity Relationships

```
AgentState
├── messages (Sequence[BaseMessage])
├── current_presentation_id ──────────┐
├── current_presentation_url          │
└── user_request                      │
                                      │
                                      ▼
                              PresentationInfo
                              ├── presentation_id
                              ├── title
                              ├── url
                              ├── page_count
                              └── slides ──────┐
                                               │
                                               ▼
                                        SlideInfo (multiple)
                                        ├── object_id
                                        ├── page_index
                                        ├── layout
                                        └── elements (list[str])

Tool Inputs ──────▶ Tool Logic ──────▶ ToolResult
(Pydantic models)   (API calls)        (Standardized output)
```

---

## State Transitions

### Presentation Creation Flow

1. **Initial State**: `current_presentation_id = None`
2. **Tool**: `create_presentation(title="My Deck")`
3. **Result**: `ToolResult` with `data.presentation_id`
4. **State Update**: `current_presentation_id = data.presentation_id`, `current_presentation_url = data.url`
5. **Next Action**: Agent can now reference presentation without user specifying ID

### Slide Editing Flow

1. **Prerequisites**: `current_presentation_id` is set
2. **Tool**: `get_presentation_info(current_presentation_id)`
3. **Result**: `PresentationInfo` with list of `SlideInfo`
4. **Agent Reasoning**: Identifies slide to edit by index or content
5. **Tool**: `insert_text(presentation_id, object_id, text="New content")`
6. **Result**: `ToolResult` confirming update

---

## Validation Rules Summary

| Entity | Field | Constraint |
|--------|-------|------------|
| CreatePresentationInput | title | 1-200 characters |
| AddSlideInput | insertion_index | 0 ≤ index ≤ slide_count |
| InsertTextInput | text | 1-10,000 characters |
| InsertTextInput | insertion_index | 0 ≤ index ≤ text_length |
| DeleteSlideInput | N/A | Cannot delete last remaining slide |
| PresentationInfo | page_count | Must match len(slides) |
| SlideInfo | page_index | Sequential 0-based indices |
| ToolResult | success | Boolean, determines error fields |

---

## Technical Debt / Future Enhancements

1. **State Persistence**: Serialize `AgentState` to disk for session continuity
2. **Undo/Redo Stack**: Track operation history for rollback
3. **Multi-Presentation Support**: Extend state to manage multiple presentations simultaneously
4. **Rich Content Models**: Add schemas for images, charts, tables (deferred to P3)
5. **Validation Enhancement**: Add Google Slides API constraint validation (e.g., object ID format)
6. **Async Operations**: Support asynchronous tool execution for performance

---

## Next Steps

Proceed to generate:
1. `contracts/langgraph-tools.md` - Detailed tool API specifications
2. `quickstart.md` - Setup and usage guide
