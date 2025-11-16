# LangGraph Tool Contracts: AI Slides Agent

**Feature**: 001-slides-agent
**Date**: 2025-11-15
**Purpose**: Define tool API contracts for Google Slides operations

## Overview

This document specifies the LangGraph tool interface for the AI Slides Agent. Each tool represents a discrete Google Slides operation that the agent can invoke. Tools follow LangChain's tool protocol with Pydantic input schemas and standardized return values.

---

## Tool Catalog

| Tool Name | Purpose | User Story | Priority |
|-----------|---------|------------|----------|
| `create_presentation` | Create new Google Slides presentation | US1 | P1 |
| `get_presentation_info` | Retrieve presentation metadata and structure | US2, US3 | P1 |
| `add_slide` | Add new slide to presentation | US1, US2 | P1 |
| `insert_text` | Add text to slide elements | US1, US2 | P1 |
| `delete_slide` | Remove slide from presentation | US2 | P2 |
| `update_slide_text` | Replace existing text in slide | US2 | P2 |
| `move_slide` | Reorder slide position | US3 | P3 |

---

## Tool Specifications

### 1. create_presentation

**Purpose**: Creates a new Google Slides presentation

**Input Schema**:
```python
class CreatePresentationInput(BaseModel):
    title: str = Field(
        description="Title of the new presentation",
        min_length=1,
        max_length=200
    )
```

**Returns**: `ToolResult`
```python
{
    "success": true,
    "message": "Created presentation 'Climate Change Presentation'",
    "data": {
        "presentation_id": "1a2b3c4d5e6f7g8h9i",
        "url": "https://docs.google.com/presentation/d/1a2b3c4d5e6f7g8h9i",
        "title": "Climate Change Presentation"
    }
}
```

**Behavior**:
- Creates presentation in user's Google Drive root folder
- Presentation starts with one blank slide
- Updates agent state: `current_presentation_id` and `current_presentation_url`

**Error Cases**:
- `AUTH_FAILED`: OAuth token invalid/expired
- `RATE_LIMIT`: API quota exceeded
- `NETWORK_ERROR`: Connection failure

**Example Usage**:
```python
result = create_presentation(title="Q4 Business Review")
# Agent can now reference result['data']['presentation_id'] for subsequent operations
```

**API Mapping**: Google Slides `presentations.create`

---

### 2. get_presentation_info

**Purpose**: Retrieves metadata about a presentation including all slides

**Input Schema**:
```python
class GetPresentationInfoInput(BaseModel):
    presentation_id: str = Field(
        description="Presentation ID to retrieve information for"
    )
```

**Returns**: `ToolResult` with `PresentationInfo` in data
```python
{
    "success": true,
    "message": "Retrieved presentation 'Climate Change Presentation'",
    "data": {
        "presentation_id": "1a2b3c4d5e6f7g8h9i",
        "title": "Climate Change Presentation",
        "url": "https://docs.google.com/presentation/d/1a2b3c4d5e6f7g8h9i",
        "page_count": 3,
        "slides": [
            {
                "object_id": "slide_id_1",
                "page_index": 0,
                "layout": "TITLE",
                "elements": ["text_box_1", "text_box_2"]
            },
            {
                "object_id": "slide_id_2",
                "page_index": 1,
                "layout": "BODY",
                "elements": ["text_box_3", "shape_1"]
            },
            {
                "object_id": "slide_id_3",
                "page_index": 2,
                "layout": "BLANK",
                "elements": []
            }
        ]
    }
}
```

**Behavior**:
- Fetches current presentation structure from Google Slides API
- Lists all slides with their object IDs and layouts
- Provides element IDs for text manipulation

**Error Cases**:
- `NOT_FOUND`: Presentation ID does not exist
- `AUTH_FAILED`: No read permission
- `INVALID_REQUEST`: Malformed presentation ID

**Example Usage**:
```python
# Agent needs to find the title slide to edit it
info = get_presentation_info(presentation_id="1a2b3c4d5e6f7g8h9i")
title_slide = next(s for s in info['data']['slides'] if s['layout'] == 'TITLE')
# Now agent knows object_id to target for text updates
```

**API Mapping**: Google Slides `presentations.get`

---

### 3. add_slide

**Purpose**: Adds a new slide to a presentation

**Input Schema**:
```python
class AddSlideInput(BaseModel):
    presentation_id: str = Field(
        description="Target presentation ID"
    )
    insertion_index: int | None = Field(
        default=None,
        ge=0,
        description="Position to insert slide (0-based). None appends to end."
    )
    layout: str = Field(
        default="BLANK",
        description="Slide layout: BLANK, TITLE, BODY, SECTION_HEADER, etc."
    )
```

**Returns**: `ToolResult`
```python
{
    "success": true,
    "message": "Added slide at position 2 with TITLE layout",
    "data": {
        "presentation_id": "1a2b3c4d5e6f7g8h9i",
        "slide_object_id": "new_slide_id_123",
        "page_index": 2,
        "layout": "TITLE"
    }
}
```

**Behavior**:
- Inserts slide at specified index (or end if None)
- Slide is created with predefined layout template
- Returns object ID of new slide for subsequent text insertion

**Layout Options**:
- `BLANK`: Empty slide
- `TITLE`: Title slide (large title, subtitle)
- `BODY`: Title and body content
- `SECTION_HEADER`: Section title slide
- (Additional Google Slides layouts supported)

**Error Cases**:
- `NOT_FOUND`: Presentation doesn't exist
- `INVALID_REQUEST`: Invalid layout name or insertion index out of bounds

**Example Usage**:
```python
# Add a title slide at the beginning
result = add_slide(
    presentation_id="1a2b3c4d5e6f7g8h9i",
    insertion_index=0,
    layout="TITLE"
)
slide_id = result['data']['slide_object_id']
```

**API Mapping**: Google Slides `presentations.batchUpdate` with `createSlide` request

---

### 4. insert_text

**Purpose**: Inserts or appends text to a text box or shape on a slide

**Input Schema**:
```python
class InsertTextInput(BaseModel):
    presentation_id: str = Field(
        description="Target presentation ID"
    )
    object_id: str = Field(
        description="Object ID of text box or shape to insert text into"
    )
    text: str = Field(
        description="Text content to insert",
        min_length=1,
        max_length=10000
    )
    insertion_index: int = Field(
        default=0,
        ge=0,
        description="Character position to insert at (0 = start)"
    )
```

**Returns**: `ToolResult`
```python
{
    "success": true,
    "message": "Inserted text into object 'text_box_1'",
    "data": {
        "presentation_id": "1a2b3c4d5e6f7g8h9i",
        "object_id": "text_box_1",
        "text_inserted": "Climate Change: A Global Challenge",
        "final_text_length": 35
    }
}
```

**Behavior**:
- Inserts text at specified character index
- Default `insertion_index=0` prepends text
- Use after calling `get_presentation_info` to identify target object IDs

**Error Cases**:
- `NOT_FOUND`: Object ID doesn't exist in presentation
- `INVALID_REQUEST`: Object is not a text-containing element (e.g., trying to insert text into an image)
- `INVALID_REQUEST`: Insertion index exceeds current text length

**Example Usage**:
```python
# Add title to a slide's title text box
insert_text(
    presentation_id="1a2b3c4d5e6f7g8h9i",
    object_id="title_text_box_id",
    text="Introduction to Machine Learning",
    insertion_index=0  # Replace existing text or insert at start
)
```

**API Mapping**: Google Slides `presentations.batchUpdate` with `insertText` request

---

### 5. delete_slide

**Purpose**: Removes a slide from a presentation

**Input Schema**:
```python
class DeleteSlideInput(BaseModel):
    presentation_id: str = Field(
        description="Target presentation ID"
    )
    object_id: str = Field(
        description="Object ID of the slide to delete"
    )
```

**Returns**: `ToolResult`
```python
{
    "success": true,
    "message": "Deleted slide at position 2",
    "data": {
        "presentation_id": "1a2b3c4d5e6f7g8h9i",
        "deleted_object_id": "slide_id_2",
        "remaining_slide_count": 4
    }
}
```

**Behavior**:
- Permanently deletes slide from presentation
- Cannot delete last remaining slide (Google Slides constraint)
- Slides after deleted slide shift down in index

**Error Cases**:
- `NOT_FOUND`: Slide object ID doesn't exist
- `INVALID_REQUEST`: Attempting to delete last remaining slide
- `AUTH_FAILED`: No edit permission

**Example Usage**:
```python
# User: "Delete the last slide"
# Agent retrieves presentation info, identifies last slide object ID
delete_slide(
    presentation_id="1a2b3c4d5e6f7g8h9i",
    object_id="last_slide_object_id"
)
```

**API Mapping**: Google Slides `presentations.batchUpdate` with `deleteObject` request

---

### 6. update_slide_text

**Purpose**: Replaces existing text in a text box (alternative to insert_text for full replacement)

**Input Schema**:
```python
class UpdateSlideTextInput(BaseModel):
    presentation_id: str = Field(
        description="Target presentation ID"
    )
    object_id: str = Field(
        description="Object ID of text box to update"
    )
    new_text: str = Field(
        description="New text content (replaces all existing text)",
        max_length=10000
    )
```

**Returns**: `ToolResult`
```python
{
    "success": true,
    "message": "Updated text in object 'text_box_3'",
    "data": {
        "presentation_id": "1a2b3c4d5e6f7g8h9i",
        "object_id": "text_box_3",
        "new_text": "Renewable Energy Solutions",
        "previous_text_length": 15,
        "new_text_length": 27
    }
}
```

**Behavior**:
- Deletes all existing text in the element
- Inserts new text
- Simpler than `insert_text` for full replacements

**Error Cases**:
- Same as `insert_text`

**Example Usage**:
```python
# User: "Change the title of slide 2 to 'New Title'"
# Agent identifies title text box object ID
update_slide_text(
    presentation_id="1a2b3c4d5e6f7g8h9i",
    object_id="title_box_slide_2",
    new_text="New Title"
)
```

**API Mapping**: Google Slides `presentations.batchUpdate` with `deleteText` followed by `insertText`

---

### 7. move_slide

**Purpose**: Changes the position of a slide within the presentation

**Input Schema**:
```python
class MoveSlideInput(BaseModel):
    presentation_id: str = Field(
        description="Target presentation ID"
    )
    object_id: str = Field(
        description="Object ID of slide to move"
    )
    new_index: int = Field(
        ge=0,
        description="New zero-based position for the slide"
    )
```

**Returns**: `ToolResult`
```python
{
    "success": true,
    "message": "Moved slide from position 2 to position 4",
    "data": {
        "presentation_id": "1a2b3c4d5e6f7g8h9i",
        "object_id": "slide_id_2",
        "previous_index": 2,
        "new_index": 4
    }
}
```

**Behavior**:
- Reorders slide to new position
- Other slides shift to accommodate
- Useful for user requests like "Move this slide to the end"

**Error Cases**:
- `NOT_FOUND`: Slide doesn't exist
- `INVALID_REQUEST`: New index out of bounds

**Example Usage**:
```python
# User: "Move slide 2 to position 4"
move_slide(
    presentation_id="1a2b3c4d5e6f7g8h9i",
    object_id="slide_id_at_position_2",
    new_index=4
)
```

**API Mapping**: Google Slides `presentations.batchUpdate` with `updateSlidesPosition` request

---

## Tool Invocation Pattern

### Agent-Tool Interaction Flow

```
User Request
    ↓
Agent (LLM) analyzes request
    ↓
Agent decides which tool(s) to use
    ↓
Tool invoked with parameters
    ↓
Tool calls Google Slides API
    ↓
Tool returns ToolResult
    ↓
Agent updates state (if needed)
    ↓
Agent decides: continue or respond to user
    ↓
[Loop or Return final response]
```

### Multi-Step Example

**User**: "Create a presentation about solar energy with 3 slides"

**Agent Execution**:
```
1. Agent calls: create_presentation(title="Solar Energy")
   → Result: presentation_id="abc123"
   → State updated: current_presentation_id="abc123"

2. Agent calls: add_slide(presentation_id="abc123", insertion_index=0, layout="TITLE")
   → Result: slide_object_id="slide_1"

3. Agent calls: get_presentation_info(presentation_id="abc123")
   → Result: Identifies text box IDs on title slide

4. Agent calls: insert_text(
       presentation_id="abc123",
       object_id="title_text_box",
       text="Solar Energy: Powering the Future"
   )

5. Agent calls: add_slide(presentation_id="abc123", layout="BODY")
   → Result: slide_object_id="slide_2"

6. [Continues adding slides and content...]

7. Agent returns: "Created a 3-slide presentation about solar energy: [URL]"
```

---

## Error Handling Strategy

All tools return `ToolResult` with consistent error structure:

```python
{
    "success": false,
    "message": "Failed to create presentation",
    "data": null,
    "error": "Authentication failed: Token expired. Please run authentication again.",
    "error_code": "AUTH_FAILED"
}
```

### Agent Error Response Pattern

When a tool returns `success=false`, the agent should:

1. **AUTH_FAILED**: Inform user to re-authenticate
   - "Your Google Slides access has expired. Please re-run authentication."

2. **RATE_LIMIT**: Inform user and suggest retry
   - "Google API rate limit reached. Please wait a few minutes and try again."

3. **NOT_FOUND**: Ask user for clarification
   - "I couldn't find that presentation. Can you provide the presentation ID or title?"

4. **INVALID_REQUEST**: Retry with corrected parameters
   - If agent made a mistake (e.g., wrong object ID), use `get_presentation_info` to find correct ID

5. **NETWORK_ERROR**: Inform user
   - "Network connection failed. Please check your internet connection."

---

## Tool Composability

Tools are designed to be composable for complex workflows:

### Pattern 1: Create → Populate
```python
# Create presentation
result1 = create_presentation(title="My Deck")
pid = result1['data']['presentation_id']

# Add slides
result2 = add_slide(presentation_id=pid, layout="TITLE")
slide_id = result2['data']['slide_object_id']

# Add content
result3 = insert_text(presentation_id=pid, object_id=..., text="...")
```

### Pattern 2: Query → Edit
```python
# Get presentation structure
info = get_presentation_info(presentation_id=pid)

# Find target slide
target_slide = info['data']['slides'][2]  # Third slide

# Edit it
update_slide_text(
    presentation_id=pid,
    object_id=target_slide['elements'][0],
    new_text="Updated content"
)
```

### Pattern 3: Batch Operations
```python
# Agent can loop to add multiple slides
for topic in ["Intro", "Problem", "Solution", "Conclusion"]:
    add_slide(presentation_id=pid, layout="BODY")
    # Then populate each slide...
```

---

## Testing Strategy

### Manual Testing (MVP)

Test tools interactively in Jupyter notebook:

```python
# Test create
result = create_presentation(title="Test Deck")
assert result['success'] == True

# Test add slide
pid = result['data']['presentation_id']
result2 = add_slide(presentation_id=pid, layout="TITLE")
assert result2['success'] == True

# Verify in Google Slides web UI
print(result['data']['url'])  # Open in browser to verify
```

### Future Automated Testing

```python
# Unit tests for each tool
def test_create_presentation():
    result = create_presentation(title="Test")
    assert result['success'] == True
    assert 'presentation_id' in result['data']
    # Cleanup: delete test presentation

def test_error_handling():
    result = create_presentation(title="")  # Invalid: empty title
    assert result['success'] == False
    assert result['error_code'] == 'INVALID_REQUEST'
```

---

## Performance Considerations

### API Rate Limits

- Google Slides API has per-user quotas (typically 300 requests per minute)
- Each tool invocation = 1 API request (except `update_slide_text` = 2 requests)
- For complex presentations with many operations, agent may hit rate limits

### Optimization Strategies (Future)

1. **Batch Updates**: Combine multiple operations into single `batchUpdate` call
2. **Caching**: Cache presentation info to avoid repeated `get_presentation_info` calls
3. **Request Throttling**: Add delays between operations if approaching rate limits

---

## Security Considerations

1. **OAuth Scope**: Tools require `presentations` and `drive.file` scopes
2. **User Authorization**: User must explicitly authorize access to their Google account
3. **Presentation Access**: Tools can only access presentations the user owns or has edit permission for
4. **No Data Exfiltration**: Tools don't send presentation content anywhere except Google APIs

---

## Next Steps

1. Implement tools in `src/tools/` modules
2. Integrate tools into LangGraph agent (`src/agent/graph.py`)
3. Test each tool manually in Jupyter notebook
4. Create `quickstart.md` with usage examples
