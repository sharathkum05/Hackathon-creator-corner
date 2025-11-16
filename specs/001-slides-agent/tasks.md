# Tasks: AI Slides Agent

**Input**: Design documents from `/specs/001-slides-agent/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, google_slides_api_setup.md (for context on steps already taken to setup API), contracts/

**Tests**: No automated tests for MVP (rapid prototyping approach with manual testing via Jupyter notebooks)

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `notebooks/` at repository root
- Paths shown below use single project structure per plan.md

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project directory structure per plan.md (src/agent/, src/tools/, src/slides_api/, src/cli/, notebooks/)
- [X] T002 Initialize pyproject.toml with UV for Python 3.11+ project
- [X] T003 [P] Add core dependencies to pyproject.toml (langgraph, google-api-python-client, google-auth-oauthlib, langchain-core, pydantic)
- [X] T004 [P] Add development dependencies to pyproject.toml (jupyter, ipykernel)
- [X] T005 [P] Add LLM provider dependency to pyproject.toml (langchain-anthropic or langchain-openai)
- [X] T006 Virtual Environment is already created, you can directly install dependcencies with uv pip install
- [X] T007 [P] Create __init__.py files for all src packages (src/agent/, src/tools/, src/slides_api/, src/cli/)
- [X] T008 [P] Update .gitignore to exclude credentials.json, token.json, and .venv
- [X] T009 Create README.md with basic project description and link to quickstart.md

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T010 Implement OAuth 2.0 authentication flow in src/slides_api/auth.py (get_credentials function with token caching)
- [X] T011 Implement Google Slides API client wrapper in src/slides_api/client.py (initialize service with credentials)
- [X] T012 Define AgentState schema in src/agent/state.py (messages, current_presentation_id, current_presentation_url, user_request)
- [X] T013 Define ToolResult schema in src/tools/__init__.py (success, message, data, error, error_code)
- [X] T014 Create base tool error handling utilities in src/tools/__init__.py (handle_api_error function)

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Create New Presentation from Natural Language (Priority: P1) 🎯 MVP

**Goal**: Enable users to create complete Google Slides presentations by providing natural language descriptions. The agent will interpret the request, create the presentation, add slides, and populate with appropriate content.

**Independent Test**: Provide text description "Create a 5-slide pitch deck about renewable energy" and verify a new Google Slides presentation is created with 5 slides containing relevant content about renewable energy.

### Implementation for User Story 1

- [X] T015 [P] [US1] Define CreatePresentationInput schema in src/tools/create.py (title field with validation)
- [X] T016 [P] [US1] Define AddSlideInput schema in src/tools/create.py (presentation_id, insertion_index, layout fields)
- [X] T017 [P] [US1] Define InsertTextInput schema in src/tools/create.py (presentation_id, object_id, text, insertion_index fields)
- [X] T018 [US1] Implement create_presentation tool in src/tools/create.py (calls presentations.create API, returns ToolResult with presentation_id and url)
- [X] T019 [US1] Implement add_slide tool in src/tools/create.py (calls batchUpdate with createSlide request, returns slide object_id)
- [X] T020 [US1] Implement insert_text tool in src/tools/create.py (calls batchUpdate with insertText request)
- [X] T021 [P] [US1] Define GetPresentationInfoInput schema in src/tools/query.py (presentation_id field)
- [X] T022 [US1] Implement get_presentation_info tool in src/tools/query.py (calls presentations.get, returns PresentationInfo with slides)
- [X] T023 [US1] Create LangGraph StateGraph agent in src/agent/graph.py (define nodes for agent, tools, end)
- [X] T024 [US1] Configure LLM for agent in src/agent/graph.py (ChatAnthropic or ChatOpenAI with system prompt)
- [X] T025 [US1] Register US1 tools with agent in src/agent/graph.py (create_presentation, add_slide, insert_text, get_presentation_info)
- [X] T026 [US1] Implement agent loop logic in src/agent/graph.py (conditional edges for tool calling, state updates)
- [X] T027 [US1] Add state update logic for current_presentation_id in src/agent/graph.py (update when presentation created)
- [X] T028 [US1] Create command-line interface in src/cli/main.py (accept user request, invoke agent, display presentation URL)
- [X] T029 [US1] Create Jupyter notebook demo in notebooks/agent_demo.ipynb (US1 example: create presentation with multiple slides)

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently. Users can create presentations from natural language.

---

## Phase 4: User Story 2 - Edit Existing Presentation Content (Priority: P2)

**Goal**: Enable users to modify existing presentations with natural language commands. The agent identifies the target presentation, locates slides/elements, and applies requested edits.

**Independent Test**: Create a test presentation, then request "Change the title of slide 2 to 'New Title'" and verify the change is applied correctly.

### Implementation for User Story 2

- [ ] T030 [P] [US2] Define DeleteSlideInput schema in src/tools/edit.py (presentation_id, object_id fields)
- [ ] T031 [P] [US2] Define UpdateSlideTextInput schema in src/tools/edit.py (presentation_id, object_id, new_text fields)
- [ ] T032 [US2] Implement delete_slide tool in src/tools/edit.py (calls batchUpdate with deleteObject request, validates not last slide)
- [ ] T033 [US2] Implement update_slide_text tool in src/tools/edit.py (calls deleteText then insertText in batchUpdate)
- [ ] T034 [US2] Register US2 tools with agent in src/agent/graph.py (delete_slide, update_slide_text)
- [ ] T035 [US2] Enhance agent prompt in src/agent/graph.py to handle edit operations (identify slides by position or content description)
- [ ] T036 [US2] Add notebook cells in notebooks/agent_demo.ipynb (US2 examples: edit title, add bullet point, delete slide)

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently. Users can both create and edit presentations.

---

## Phase 5: User Story 3 - Multi-Step Presentation Workflows (Priority: P3)

**Goal**: Enable complex multi-step workflows with maintained context. The agent remembers the current presentation across multiple commands in a session.

**Independent Test**: Issue sequence "Create a sales presentation" → "Add a conclusion slide" → "Move slide 2 to position 4" and verify all operations execute with preserved context.

### Implementation for User Story 3

- [ ] T037 [P] [US3] Define MoveSlideInput schema in src/tools/edit.py (presentation_id, object_id, new_index fields)
- [ ] T038 [US3] Implement move_slide tool in src/tools/edit.py (calls batchUpdate with updateSlidesPosition request)
- [ ] T039 [US3] Register US3 tools with agent in src/agent/graph.py (move_slide)
- [ ] T040 [US3] Enhance agent prompt in src/agent/graph.py to use current_presentation_id for context (reference "this presentation", "current presentation")
- [ ] T041 [US3] Add conversation loop support to src/cli/main.py (optional: maintain state across CLI invocations for session)
- [ ] T042 [US3] Add notebook cells in notebooks/agent_demo.ipynb (US3 example: multi-step workflow with 3+ consecutive commands)

**Checkpoint**: All user stories should now be independently functional. Agent supports complex workflows with full context.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T043 [P] Add error handling for authentication failures in src/slides_api/auth.py (clear error messages, prompt for re-auth)
- [ ] T044 [P] Add error handling for API rate limits in src/tools/__init__.py (exponential backoff retry logic)
- [ ] T045 [P] Add logging throughout agent execution in src/agent/graph.py (DEBUG level for tool calls, INFO for state updates)
- [ ] T046 Add environment variable support in src/agent/graph.py (LLM_PROVIDER, ANTHROPIC_API_KEY, OPENAI_API_KEY)
- [ ] T047 [P] Create example credentials setup script in scripts/setup_credentials.py (guides user through OAuth setup)
- [ ] T048 Validate quickstart.md instructions work end-to-end (manual verification of setup steps)
- [ ] T049 [P] Add docstrings to all tool functions in src/tools/ (clear descriptions for LLM and developers)
- [ ] T050 Create presentation examples in notebooks/ (save sample outputs demonstrating each user story)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Story 1 (Phase 3)**: Depends on Foundational phase completion - MVP delivery point
- **User Story 2 (Phase 4)**: Depends on Foundational phase completion - Independent of US1
- **User Story 3 (Phase 5)**: Depends on Foundational phase completion - Independent of US1/US2
- **Polish (Phase 6)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Reuses tools from US1 (get_presentation_info) but is independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Extends agent context awareness but is independently testable

### Within Each User Story

- Schemas before tool implementations
- Query tools (get_presentation_info) before tools that use presentation data
- Tools before agent integration
- Agent graph before CLI/notebook demos
- Core functionality before edge case handling

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel (T003, T004, T005, T007, T008 - different files)
- All schema definitions within a user story can run in parallel:
  - US1: T015, T016, T017, T021 (different input schemas)
  - US2: T030, T031 (different input schemas)
  - US3: T037 (single schema)
- Polish tasks marked [P] can run in parallel (T043, T044, T045, T047, T049 - different files/concerns)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)

---

## Parallel Example: User Story 1

```bash
# Launch all schemas for User Story 1 together:
Task: T015 "Define CreatePresentationInput schema in src/tools/create.py"
Task: T016 "Define AddSlideInput schema in src/tools/create.py"
Task: T017 "Define InsertTextInput schema in src/tools/create.py"
Task: T021 "Define GetPresentationInfoInput schema in src/tools/query.py"
# These can all be worked on simultaneously (different schemas, different files)
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup (T001-T009)
2. Complete Phase 2: Foundational (T010-T014) - CRITICAL, blocks all stories
3. Complete Phase 3: User Story 1 (T015-T029)
4. **STOP and VALIDATE**: Test US1 independently
   - Run notebooks/agent_demo.ipynb US1 cells
   - Test CLI: `python -m src.cli.main "Create a presentation about AI with 3 slides"`
   - Verify presentation created in Google Slides with appropriate content
5. If working: You have a demo-ready MVP!

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → **MVP DEMO** (create presentations from scratch)
3. Add User Story 2 → Test independently → **ENHANCED DEMO** (create + edit presentations)
4. Add User Story 3 → Test independently → **FULL DEMO** (complex multi-step workflows)
5. Add Polish → Production-ready features (error handling, logging, retry logic)

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together (T001-T014)
2. Once Foundational is done:
   - Developer A: User Story 1 (T015-T029) - MVP path
   - Developer B: User Story 2 (T030-T036) - Editing features
   - Developer C: User Story 3 (T037-T042) - Advanced workflows
3. Stories complete and integrate independently (agent registers new tools as they're built)
4. Team tackles Polish together (T043-T050)

---

## Testing Strategy (Manual for MVP)

### User Story 1 Testing

**Test Scenario 1**: Simple creation
```python
# In notebooks/agent_demo.ipynb
result = agent.invoke({
    "user_request": "Create a presentation about machine learning with 3 slides"
})
# Verify: presentation created, has 3 slides, content relates to ML
```

**Test Scenario 2**: Detailed creation
```python
result = agent.invoke({
    "user_request": "Make a pitch deck with problem, solution, and market slides"
})
# Verify: 3 slides with appropriate titles and content for each section
```

**Test Scenario 3**: Business presentation
```python
result = agent.invoke({
    "user_request": "Create a quarterly business review presentation"
})
# Verify: multiple slides covering standard business review sections
```

### User Story 2 Testing

**Test Scenario 1**: Edit title
```python
# First create a presentation, then edit
result = agent.invoke({
    "user_request": "Change the title of the Introduction slide to 'Welcome'"
})
# Verify: slide title updated correctly
```

**Test Scenario 2**: Add content
```python
result = agent.invoke({
    "user_request": "Add a bullet point about sustainability to slide 2"
})
# Verify: new bullet point added with sustainability content
```

**Test Scenario 3**: Delete slide
```python
result = agent.invoke({
    "user_request": "Delete the last slide"
})
# Verify: last slide removed, presentation slide count decreased by 1
```

### User Story 3 Testing

**Test Scenario 1**: Context preservation
```python
# Create presentation
result1 = agent.invoke({
    "user_request": "Create a sales presentation"
})
# Follow-up without specifying presentation ID
result2 = agent.invoke({
    "user_request": "Now add a conclusion slide"
})
# Verify: slide added to same presentation from result1
```

**Test Scenario 2**: Slide reordering
```python
result = agent.invoke({
    "user_request": "Move slide 2 to position 4"
})
# Verify: slide reordered correctly
```

**Test Scenario 3**: Complex workflow
```python
result = agent.invoke({
    "user_request": "Create a presentation about AI, add 5 slides, add images to each slide"
})
# Note: Image support is P3, agent should handle gracefully or defer
```

---

## Notes

- [P] tasks = different files, no dependencies, safe to parallelize
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Manual testing via Jupyter notebooks aligns with rapid prototyping principle
- No automated tests for MVP (noted in plan.md as acceptable per Constitution IV)
- File paths explicitly stated in every task description
- Stop at any checkpoint to validate story independently before continuing
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence

---

## Task Count Summary

- **Total Tasks**: 50
- **Phase 1 (Setup)**: 9 tasks
- **Phase 2 (Foundational)**: 5 tasks
- **Phase 3 (User Story 1 - P1)**: 15 tasks
- **Phase 4 (User Story 2 - P2)**: 7 tasks
- **Phase 5 (User Story 3 - P3)**: 6 tasks
- **Phase 6 (Polish)**: 8 tasks

**Parallel Opportunities**: 15 tasks marked [P] can run in parallel

**MVP Scope** (minimum for demo):
- Phase 1: Setup (9 tasks)
- Phase 2: Foundational (5 tasks)
- Phase 3: User Story 1 (15 tasks)
- **Total MVP**: 29 tasks

**Estimated Effort**:
- MVP (US1 only): ~1-2 days for rapid prototyping
- MVP + US2: ~2-3 days
- Full feature (US1+US2+US3): ~3-4 days
- Full feature + Polish: ~4-5 days

All tasks follow strict checklist format with IDs, optional [P] and [Story] markers, and exact file paths for immediate execution.
