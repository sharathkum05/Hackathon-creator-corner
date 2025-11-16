# Research: AI Slides Agent

**Feature**: 001-slides-agent
**Date**: 2025-11-15
**Purpose**: Research technical decisions and best practices for implementing LangGraph-based Google Slides agent

## Research Questions

1. How to structure LangGraph agents with multiple tools?
2. What are the key Google Slides API operations needed for create/edit workflows?
3. How to handle OAuth 2.0 authentication for Google APIs in a CLI/notebook environment?
4. What are the best practices for LangGraph tool schema definition?
5. How to maintain conversational state across multi-step agent workflows?

---

## 1. LangGraph Agent Architecture

### Decision: StateGraph with Tool-Calling Loop

**Rationale**: LangGraph's `StateGraph` provides a clean pattern for building agents that:
- Maintain state across multiple tool invocations
- Support tool-calling loops where the LLM decides which tools to use
- Handle errors and retries gracefully

**Chosen Approach**:
- Use `StateGraph` with a custom state schema (Pydantic model)
- Define nodes for: `agent` (LLM decision), `tools` (tool execution), `end` (completion)
- Use conditional edges to loop between agent and tools until task completion

**Alternatives Considered**:
- **Plain LangChain agent**: Less control over graph flow, harder to customize state
- **Custom loop implementation**: More code, reinvents LangGraph patterns
- **Rejected because**: StateGraph provides exactly the right abstraction for multi-step workflows

**Implementation References**:
- LangGraph documentation: Tool-calling agent pattern
- State should include: `messages` (conversation history), `current_presentation_id` (context), `user_request` (original instruction)

---

## 2. Google Slides API Operations

### Decision: Core Operations Mapped to LangGraph Tools

**Rationale**: Google Slides API uses a batch update pattern where multiple requests can be sent in a single API call. However, for agent simplicity, we'll wrap individual operations as separate tools.

**Chosen Operations**:

1. **presentations.create**
   - Creates new presentation
   - Returns presentation ID
   - Tool: `create_presentation(title: str) -> dict`

2. **presentations.get**
   - Retrieves presentation metadata and structure
   - Lists all slides and their object IDs
   - Tool: `get_presentation_info(presentation_id: str) -> dict`

3. **presentations.batchUpdate** with specific request types:
   - **createSlide**: Add new slide
     - Tool: `add_slide(presentation_id: str, insertion_index: int, layout: str) -> dict`
   - **insertText**: Add text to shape/text box
     - Tool: `insert_text(presentation_id: str, object_id: str, text: str) -> dict`
   - **deleteObject**: Remove slide or element
     - Tool: `delete_slide(presentation_id: str, object_id: str) -> dict`
   - **updateTextStyle**: Modify text formatting (deferred to P3)
   - **createShape**: Add shapes (deferred to P3)

**Alternatives Considered**:
- **Single monolithic `execute_slides_operation` tool**: Less composable, harder for LLM to reason about
- **Direct batchUpdate exposure**: Too low-level, requires LLM to understand Google Slides API specifics
- **Rejected because**: Individual tools are more aligned with LangGraph's tool-calling paradigm

**API Reference**:
- https://developers.google.com/slides/api/reference/rest/v1/presentations
- https://developers.google.com/slides/api/reference/rest/v1/presentations/request

---

## 3. OAuth 2.0 Authentication Strategy

### Decision: Installed Application Flow with Token Caching

**Rationale**: For a local CLI/notebook agent, the "installed application" OAuth flow is appropriate. User authorizes once, and tokens are cached locally.

**Chosen Approach**:
1. Use `google-auth-oauthlib` library's `InstalledAppFlow`
2. Store credentials in `credentials.json` (OAuth client ID/secret)
3. Cache access/refresh tokens in `token.json`
4. Implement token refresh logic to handle expired access tokens
5. Scopes required:
   - `https://www.googleapis.com/auth/presentations` (read/write presentations)
   - `https://www.googleapis.com/auth/drive.file` (create files in Drive)

**Authentication Flow**:
```python
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
import pickle
import os

SCOPES = [
    'https://www.googleapis.com/auth/presentations',
    'https://www.googleapis.com/auth/drive.file'
]

def get_credentials():
    creds = None
    if os.path.exists('token.json'):
        creds = pickle.load(open('token.json', 'rb'))

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                'credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)

        pickle.dump(creds, open('token.json', 'wb'))

    return creds
```

**Alternatives Considered**:
- **Service account**: Requires domain-wide delegation, overkill for personal use
- **OAuth playground**: Manual token copying, not sustainable
- **Rejected because**: Installed app flow is the standard for local applications

**Security Considerations**:
- `credentials.json` and `token.json` must be gitignored (already in `.gitignore`)
- Tokens grant full access to user's Google Slides and Drive
- No token encryption at rest (acceptable for prototype, note as technical debt)

---

## 4. LangGraph Tool Schema Definition

### Decision: Pydantic Models with @tool Decorator

**Rationale**: LangGraph and LangChain use Pydantic for tool schema definition, providing type safety and automatic validation.

**Chosen Approach**:
```python
from langchain_core.tools import tool
from pydantic import BaseModel, Field

class CreatePresentationInput(BaseModel):
    title: str = Field(description="Title of the presentation to create")

@tool(args_schema=CreatePresentationInput)
def create_presentation(title: str) -> dict:
    """
    Creates a new Google Slides presentation with the given title.

    Returns a dictionary with 'presentation_id' and 'url'.
    """
    # Implementation calls Google Slides API
    pass
```

**Schema Best Practices**:
1. Use descriptive field descriptions (helps LLM understand tool usage)
2. Include return type documentation
3. Validate inputs with Pydantic constraints (e.g., `min_length`, `ge` for numbers)
4. Return structured dictionaries with consistent keys
5. Include error information in return value when operations fail

**Alternatives Considered**:
- **Plain Python functions with type hints**: No runtime validation
- **JSON schema directly**: More verbose, less Pythonic
- **Rejected because**: Pydantic is the LangGraph standard and provides best developer experience

---

## 5. Conversational State Management

### Decision: AgentState with Presentation Context

**Rationale**: Agent needs to track the current presentation being edited to support follow-up commands like "Now add a conclusion slide."

**Chosen State Schema**:
```python
from typing import Annotated, Sequence
from typing_extensions import TypedDict
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages

class AgentState(TypedDict):
    """State maintained across agent execution"""
    messages: Annotated[Sequence[BaseMessage], add_messages]
    current_presentation_id: str | None
    current_presentation_url: str | None
    user_request: str
```

**State Fields Explained**:
- `messages`: Full conversation history (LangGraph manages this with `add_messages` reducer)
- `current_presentation_id`: The presentation currently being worked on (set when created/opened)
- `current_presentation_url`: URL to access presentation (for user convenience)
- `user_request`: Original user instruction (for reference)

**State Update Pattern**:
- Tools that create presentations update `current_presentation_id`
- Agent can reference `current_presentation_id` for follow-up operations
- State persists across tool calls within a single agent invocation
- New user requests start fresh state (stateless across invocations for MVP)

**Alternatives Considered**:
- **Session-based state persistence**: Save state to disk between invocations
- **Presentation stack**: Track multiple presentations for complex workflows
- **Rejected because**: Simple state sufficient for MVP, can extend later

**Future Enhancement (noted as technical debt)**:
- Persist state across CLI invocations
- Support switching between multiple presentations
- Undo/redo stack for operations

---

## 6. Content Generation Strategy

### Decision: LLM-Generated Content for High-Level Requests

**Rationale**: When user requests "create a marketing slide," the agent should generate appropriate marketing content, not just create a blank slide.

**Chosen Approach**:
1. Agent uses LLM to generate content based on user's high-level description
2. Content generation happens within the agent's reasoning loop (not a separate tool)
3. Agent calls `insert_text` tool with LLM-generated content

**Example Flow**:
- User: "Create a presentation about climate change with 3 slides"
- Agent reasoning: "I need to create a presentation, then add 3 slides with climate change content"
- Agent action 1: `create_presentation(title="Climate Change")`
- Agent reasoning: "Now I'll add a title slide with an introduction"
- Agent action 2: `add_slide(presentation_id=<id>, insertion_index=0, layout="TITLE")`
- Agent action 3: `insert_text(presentation_id=<id>, object_id=<title_box>, text="Climate Change: A Global Challenge")`
- ... (continues for remaining slides)

**Alternatives Considered**:
- **Separate content generation tool**: Adds complexity, unnecessary abstraction
- **User provides all content**: Defeats purpose of AI agent
- **Rejected because**: LLM content generation is core to the agent's value proposition

---

## 7. Error Handling and Retry Strategy

### Decision: Tool-Level Error Handling with Structured Returns

**Rationale**: Tools should return structured error information that the agent can reason about, rather than raising exceptions that break the agent loop.

**Chosen Pattern**:
```python
@tool
def create_presentation(title: str) -> dict:
    """Creates a new Google Slides presentation."""
    try:
        # Call Google Slides API
        result = slides_service.presentations().create(body={'title': title}).execute()
        return {
            'success': True,
            'presentation_id': result['presentationId'],
            'url': f"https://docs.google.com/presentation/d/{result['presentationId']}"
        }
    except HttpError as e:
        return {
            'success': False,
            'error': str(e),
            'error_code': e.resp.status if hasattr(e, 'resp') else None
        }
    except Exception as e:
        return {
            'success': False,
            'error': f"Unexpected error: {str(e)}"
        }
```

**Error Categories**:
1. **Authentication errors**: Prompt user to re-authenticate
2. **Rate limit errors**: Wait and retry (exponential backoff)
3. **Invalid request errors**: Report to agent, agent can retry with corrected parameters
4. **Network errors**: Report to user, suggest checking connection

**Retry Logic**:
- Implement at Google API client level (not in individual tools)
- Use `google-api-python-client` built-in retry with exponential backoff
- Max 3 retries for transient errors

**Alternatives Considered**:
- **Exception-based error handling**: Breaks agent loop, harder to recover
- **Separate error-checking tool**: Unnecessary complexity
- **Rejected because**: Structured returns allow agent to reason about errors and decide next action

---

## 8. Development Environment Setup

### Decision: UV for Package Management, pyproject.toml for Configuration

**Rationale**: Constitutional requirement (Principle III) mandates UV usage.

**Dependencies**:
```toml
[project]
name = "hackathon-slides-agent"
version = "0.1.0"
description = "AI agent for creating and editing Google Slides presentations"
requires-python = ">=3.11"

dependencies = [
    "langgraph>=0.2.0",
    "langchain-core>=0.3.0",
    "langchain-anthropic>=0.2.0",  # or langchain-openai for OpenAI models
    "google-api-python-client>=2.100.0",
    "google-auth-oauthlib>=1.1.0",
    "google-auth-httplib2>=0.2.0",
    "pydantic>=2.5.0",
]

[project.optional-dependencies]
dev = [
    "jupyter>=1.0.0",
    "ipykernel>=6.26.0",
]
```

**Setup Commands**:
```bash
# Create virtual environment
uv venv

# Activate environment
source .venv/bin/activate  # or .venv\Scripts\activate on Windows

# Install dependencies
uv pip install -e .

# Install dev dependencies
uv pip install -e ".[dev]"
```

**Alternatives Considered**:
- **pip/requirements.txt**: Not constitutional compliant
- **poetry**: Constitutional mandate is UV
- **Rejected because**: UV is required by constitution

---

## Summary of Decisions

| Question | Decision | Key Rationale |
|----------|----------|---------------|
| Agent architecture | LangGraph StateGraph with tool-calling loop | Standard pattern for multi-step LLM workflows |
| Google Slides operations | Individual tools for each operation type | Better composability and LLM reasoning |
| Authentication | Installed app OAuth 2.0 with token caching | Standard for local CLI applications |
| Tool schemas | Pydantic models with @tool decorator | LangGraph standard, provides type safety |
| State management | AgentState with presentation context | Enables multi-step workflows with context |
| Content generation | LLM-generated within agent reasoning | Core value proposition of AI agent |
| Error handling | Structured returns from tools | Allows agent to reason about and recover from errors |
| Package management | UV with pyproject.toml | Constitutional requirement |

---

## Technical Debt / Future Enhancements

1. **Testing**: Add automated tests once prototype validated (unit tests for tools, integration tests for agent)
2. **State persistence**: Save agent state between invocations for session continuity
3. **Token encryption**: Encrypt OAuth tokens at rest
4. **Advanced editing**: Support for images, charts, themes, layouts
5. **Undo/redo**: Implement operation history and rollback
6. **Multi-user**: Handle concurrent editing scenarios
7. **Performance optimization**: Batch API requests where possible
8. **Error recovery**: More sophisticated retry strategies for transient failures

---

## Next Steps

Proceed to Phase 1:
1. Generate `data-model.md` with entity schemas
2. Create `contracts/langgraph-tools.md` with tool specifications
3. Write `quickstart.md` for setup and usage
4. Update agent context with technology decisions
