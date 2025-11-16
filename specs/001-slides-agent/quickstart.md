# Quickstart: AI Slides Agent

**Feature**: 001-slides-agent
**Last Updated**: 2025-11-15

Get the AI Slides Agent running in under 10 minutes.

---

## Prerequisites

1. **Python 3.11+** installed
2. **UV** package manager installed ([installation guide](https://github.com/astral-sh/uv))
3. **Google Cloud Project** with Slides API enabled
4. **OAuth 2.0 credentials** (`credentials.json` file)

---

## 1. Google Cloud Setup (One-Time)

### Create OAuth 2.0 Credentials

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing one
3. Enable Google Slides API:
   - Navigate to "APIs & Services" > "Library"
   - Search for "Google Slides API"
   - Click "Enable"
4. Create OAuth 2.0 credentials:
   - Go to "APIs & Services" > "Credentials"
   - Click "Create Credentials" > "OAuth client ID"
   - Application type: "Desktop app"
   - Name: "Hackathon Slides Agent"
   - Download JSON file
5. Rename downloaded file to `credentials.json`
6. Place `credentials.json` in project root directory

**Required API Scopes** (automatically requested during authorization):
- `https://www.googleapis.com/auth/presentations` (read/write presentations)
- `https://www.googleapis.com/auth/drive.file` (create files in Drive)

---

## 2. Environment Setup

### Install Dependencies

```bash
# Clone/navigate to repository
cd Hackathon-creator-corner

# Create virtual environment with UV
uv venv

# Activate virtual environment
# On macOS/Linux:
source .venv/bin/activate
# On Windows:
.venv\Scripts\activate

# Install project dependencies
uv pip install -e .

# Install development dependencies (includes Jupyter)
uv pip install -e ".[dev]"
```

### Verify Installation

```bash
# Check Python version
python --version  # Should be 3.11+

# Verify dependencies installed
python -c "import langgraph; import googleapiclient; print('Dependencies OK')"
```

---

## 3. First-Time Authentication

### Authorize Google Account

Run the authentication flow to generate `token.json`:

```bash
python -m src.slides_api.auth
```

**What happens**:
1. Opens browser window for Google account login
2. Prompts you to authorize the app to access Google Slides
3. Creates `token.json` with access/refresh tokens
4. Token is cached for future use

**Security Note**: `credentials.json` and `token.json` are gitignored. Never commit these files.

---

## 4. Test the Agent

### Option A: Jupyter Notebook (Recommended for Prototyping)

```bash
# Start Jupyter
jupyter notebook

# Open notebooks/agent_demo.ipynb
# Run cells to test agent interactively
```

**Example Notebook Commands**:
```python
from src.agent.graph import create_agent

# Initialize agent
agent = create_agent()

# Test: Create a presentation
result = agent.invoke({
    "user_request": "Create a presentation about climate change with 3 slides"
})

print(result['current_presentation_url'])  # Open in browser
```

### Option B: Command-Line Interface

```bash
# Run agent from CLI
python -m src.cli.main "Create a presentation about Python programming"

# Follow-up command (maintains context)
python -m src.cli.main "Add a slide about list comprehensions"
```

---

## 5. Usage Examples

### Create a Presentation

```python
from src.agent.graph import create_agent

agent = create_agent()

# Simple creation
result = agent.invoke({
    "user_request": "Create a 5-slide pitch deck about renewable energy"
})

# Access created presentation
print(f"Presentation URL: {result['current_presentation_url']}")
print(f"Presentation ID: {result['current_presentation_id']}")
```

### Edit an Existing Presentation

```python
# Edit by continuation (within same agent invocation)
result = agent.invoke({
    "user_request": "Now change the title of slide 2 to 'Solar Solutions'"
})

# Or specify presentation ID explicitly
result = agent.invoke({
    "user_request": "Add a conclusion slide to presentation <presentation_id>"
})
```

### Multi-Step Workflow

```python
# Complex request handled as multiple steps
result = agent.invoke({
    "user_request": """
    Create a sales presentation with:
    1. Title slide: 'Q4 Sales Report'
    2. Overview slide with our key metrics
    3. Achievements slide
    4. Challenges slide
    5. Action items slide
    """
})
```

---

## 6. Tool Reference

The agent has access to these tools:

| Tool | Purpose | Example |
|------|---------|---------|
| `create_presentation` | Create new presentation | "Create a deck about AI" |
| `add_slide` | Add slide to presentation | "Add a conclusion slide" |
| `insert_text` | Add text to slide | "Add title 'Introduction'" |
| `delete_slide` | Remove slide | "Delete the last slide" |
| `update_slide_text` | Replace text | "Change title to 'New Title'" |
| `get_presentation_info` | Retrieve structure | (Agent uses automatically) |
| `move_slide` | Reorder slides | "Move slide 2 to position 4" |

**Note**: You don't invoke tools directly. The agent decides which tools to use based on your natural language request.

---

## 7. Troubleshooting

### "Token expired" Error

```bash
# Re-run authentication
python -m src.slides_api.auth

# Or delete token.json and re-authenticate
rm token.json
python -m src.slides_api.auth
```

### "API quota exceeded" Error

- Google Slides API has rate limits (typically 300 requests/minute)
- Wait a few minutes and retry
- For high-volume usage, request quota increase in Google Cloud Console

### "Credentials file not found"

```bash
# Ensure credentials.json exists in project root
ls credentials.json

# If missing, download from Google Cloud Console (see Section 1)
```

### Agent Creates Unexpected Results

- Be more specific in requests (e.g., "Create a title slide" vs "Create a slide")
- Check Google Slides web UI to see actual presentation state
- Provide feedback to agent: "That's not quite right, change X to Y"

### Import Errors

```bash
# Reinstall dependencies
uv pip install -e .

# Verify virtual environment is activated
which python  # Should point to .venv/bin/python
```

---

## 8. Configuration

### Environment Variables (Optional)

Create `.env` file in project root:

```bash
# LLM Provider (defaults to Anthropic Claude)
LLM_PROVIDER=anthropic  # or 'openai'
ANTHROPIC_API_KEY=sk-ant-...
# or
OPENAI_API_KEY=sk-...

# Google Slides API
GOOGLE_CREDENTIALS_FILE=credentials.json  # default
GOOGLE_TOKEN_FILE=token.json  # default
```

### Agent Configuration

Modify `src/agent/graph.py` to customize:

```python
# Change LLM model
from langchain_anthropic import ChatAnthropic

llm = ChatAnthropic(
    model="claude-sonnet-4-5-20250929",  # or other models
    temperature=0.7  # adjust creativity
)

# Change agent behavior
# (Edit system prompt, add tools, modify state schema, etc.)
```

---

## 9. Development Workflow

### Making Changes

1. **Edit code** in `src/` directory
2. **Test in Jupyter** notebook for rapid iteration
3. **Test with CLI** for end-to-end validation
4. **Commit changes** to git

### Adding a New Tool

1. Define tool in `src/tools/` (e.g., `create.py`, `edit.py`)
2. Add input schema (Pydantic model)
3. Implement tool function with `@tool` decorator
4. Register tool in `src/agent/graph.py` agent tools list
5. Test tool in notebook

Example:
```python
# src/tools/custom.py
from langchain_core.tools import tool
from pydantic import BaseModel, Field

class MyToolInput(BaseModel):
    param: str = Field(description="Description for LLM")

@tool(args_schema=MyToolInput)
def my_custom_tool(param: str) -> dict:
    """Tool description for LLM"""
    # Implementation
    return {"success": True, "message": "Done"}
```

### Debugging

```python
# Enable verbose logging
import logging
logging.basicConfig(level=logging.DEBUG)

# See agent's decision process
result = agent.invoke(
    {"user_request": "..."},
    config={"recursion_limit": 50}  # Increase if needed
)

# Inspect messages
for msg in result['messages']:
    print(f"{msg.type}: {msg.content}")
```

---

## 10. Next Steps

### For Hackathon Demo

1. Create a sample presentation showcasing agent capabilities
2. Prepare 3-5 demo scenarios (simple to complex)
3. Test all scenarios to ensure reliability
4. Document any limitations or known issues

### For Production

1. Add automated tests (see `specs/001-slides-agent/contracts/langgraph-tools.md`)
2. Implement error recovery and retries
3. Add state persistence across sessions
4. Enhance content generation with domain-specific prompts
5. Support images, charts, and advanced formatting

---

## Resources

- **Feature Spec**: `specs/001-slides-agent/spec.md`
- **Implementation Plan**: `specs/001-slides-agent/plan.md`
- **Tool Contracts**: `specs/001-slides-agent/contracts/langgraph-tools.md`
- **Data Model**: `specs/001-slides-agent/data-model.md`
- **Google Slides API Docs**: https://developers.google.com/slides/api
- **LangGraph Docs**: https://langchain-ai.github.io/langgraph/

---

## Support

For issues or questions:
1. Check existing documentation in `specs/001-slides-agent/`
2. Review Google Slides API error codes
3. Check LangGraph troubleshooting guide
4. File issue in repository (if applicable)

---

**Happy Building! 🎉**
