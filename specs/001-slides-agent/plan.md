# Implementation Plan: AI Slides Agent

**Branch**: `001-slides-agent` | **Date**: 2025-11-15 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-slides-agent/spec.md`

**Note**: This template is filled in by the `/speckit.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Build an AI agent using LangGraph that interprets natural language instructions to create and edit Google Slides presentations via the Google Slides API. The agent will package Google Slides operations as composable LangGraph tools, maintain conversational context for multi-step workflows, and handle authentication, error handling, and content generation autonomously.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: LangGraph, google-api-python-client, google-auth-oauthlib, langchain-core (for tool schemas)
**Storage**: File-based (OAuth tokens in local files, no database required for MVP)
**Testing**: Manual testing via Jupyter notebooks and CLI runs (rapid prototyping approach)
**Target Platform**: Local development environment (macOS/Linux/Windows with Python)
**Project Type**: Single project (command-line agent with potential notebook interface)
**Performance Goals**: < 30 seconds for basic presentation creation (3-5 slides), < 5 seconds for single slide edits
**Constraints**: Google API rate limits (per-user quotas), OAuth 2.0 credential flow, network dependency
**Scale/Scope**: Single-user prototype for hackathon demonstration, ~5-10 LangGraph tools, 3 core user stories

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Principle I: Google Slides API Integration ✅ PASS

- **Requirement**: All slide operations MUST use official Google Slides API
- **Compliance**: Feature spec FR-003, FR-004, FR-005, FR-006 mandate Google Slides API usage
- **Credential Management**: OAuth 2.0 tokens stored locally (credentials.json, token.json already present in repo)
- **Rate Limiting**: FR-010 requires respect for API rate limits with retry logic
- **Status**: **COMPLIANT** - Google Slides API is the sole presentation manipulation mechanism

### Principle II: LangGraph Tool Architecture ✅ PASS

- **Requirement**: AI capabilities MUST be packaged as LangGraph tools
- **Compliance**: Implementation will create discrete tools for each operation:
  - `create_presentation` - Create new presentation
  - `add_slide` - Add slide to presentation
  - `update_slide_text` - Modify text elements
  - `delete_slide` - Remove slide
  - `get_presentation_info` - Retrieve presentation metadata
  - Additional tools as needed for editing operations
- **Tool Contracts**: Each tool will have typed input/output schemas using Pydantic
- **Composability**: Agent will chain tools for multi-step workflows (FR-007)
- **Status**: **COMPLIANT** - LangGraph tools are the primary architecture pattern

### Principle III: UV Package Management ✅ PASS

- **Requirement**: Dependencies MUST be managed via UV
- **Compliance**: Will create `pyproject.toml` with UV-managed dependencies
- **Environment**: Virtual environment managed with `uv venv`
- **Lock Files**: `uv.lock` will be generated and committed
- **Status**: **COMPLIANT** - UV will be the package manager

### Principle IV: Rapid Prototyping Over Perfection ✅ PASS

- **Requirement**: Prioritize working code over comprehensive testing
- **Compliance**:
  - Manual testing via Jupyter notebooks (precedent: `docs_and_testing/slides_api_test.ipynb`)
  - No automated test suite for MVP
  - Focus on demonstrating core functionality quickly
  - Documentation will be minimal (quickstart only)
- **Status**: **COMPLIANT** - Testing approach aligns with rapid prototyping principle

### Principle V: Simplicity and YAGNI ✅ PASS

- **Requirement**: Start simple, avoid premature abstraction
- **Compliance**:
  - Direct LangGraph agent implementation without additional frameworks
  - File-based token storage (no database)
  - Simple CLI interface initially
  - No complex error recovery or retry logic beyond basic API handling
  - Defer image/chart manipulation to future iterations
- **Status**: **COMPLIANT** - Minimal viable implementation approach

**Overall Gate Status**: ✅ **PASS** - All constitutional principles satisfied, ready for Phase 0 research

## Project Structure

### Documentation (this feature)

```text
specs/001-slides-agent/
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output (/speckit.plan command)
├── data-model.md        # Phase 1 output (/speckit.plan command)
├── quickstart.md        # Phase 1 output (/speckit.plan command)
├── contracts/           # Phase 1 output (/speckit.plan command)
│   └── langgraph-tools.md  # Tool schemas and contracts
└── tasks.md             # Phase 2 output (/speckit.tasks command - NOT created by /speckit.plan)
```

### Source Code (repository root)

```text
src/
├── agent/
│   ├── __init__.py
│   ├── graph.py           # LangGraph agent definition
│   └── state.py           # Agent state schema
├── tools/
│   ├── __init__.py
│   ├── create.py          # Presentation creation tools
│   ├── edit.py            # Slide editing tools
│   └── query.py           # Presentation query tools
├── slides_api/
│   ├── __init__.py
│   ├── auth.py            # OAuth 2.0 authentication
│   └── client.py          # Google Slides API client wrapper
└── cli/
    ├── __init__.py
    └── main.py            # Command-line interface

notebooks/
└── agent_demo.ipynb       # Interactive agent demonstration

pyproject.toml             # UV-managed dependencies
uv.lock                    # UV lock file
credentials.json           # OAuth client credentials (gitignored)
token.json                 # User OAuth tokens (gitignored)
```

**Structure Decision**: Single project structure chosen because:
- Single-user CLI/notebook agent (no frontend/backend split needed)
- All functionality is Python-based
- Simple deployment model (local execution)
- Aligns with YAGNI principle (no unnecessary project separation)

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

No violations detected. All constitutional principles are satisfied by the proposed implementation.
