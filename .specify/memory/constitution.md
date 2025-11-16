<!--
Sync Impact Report:
Version Change: None → 1.0.0 (Initial constitution)
Modified Principles: N/A (new constitution)
Added Sections:
  - Core Principles (5 principles focused on AI agent development with Google Slides API)
  - Development Workflow (rapid prototyping approach)
  - Governance
Removed Sections: N/A
Templates Status:
  ✅ plan-template.md - Constitution Check section compatible with new principles
  ✅ spec-template.md - Requirements structure aligns with API-first and simplicity principles
  ✅ tasks-template.md - Task organization supports modular LangGraph tool development
Follow-up TODOs: None
-->

# Hackathon Creator Corner Constitution

## Core Principles

### I. Google Slides API Integration

The project MUST integrate with the Google Slides API as its primary external dependency.

- All slide generation, manipulation, and retrieval operations MUST use the official Google Slides API
- Authentication and authorization MUST follow Google's OAuth 2.0 standards
- API credentials and tokens MUST be managed securely and never committed to version control
- API rate limits and quotas MUST be respected with appropriate error handling and retries
- the docs_and_testing/google_slides_api_python.md file has detailed information on using the Google Slides API, however, it is is very lengthy, so should should only be accessed with search and chunk retrieval
- docs_and_testing/google_slides_api_setup.md contains info on the initial API setup tasks that have already been completed

**Rationale**: Google Slides API is the core technical requirement enabling automated presentation generation. Proper integration ensures reliability and compliance with Google's terms of service.

### II. LangGraph Tool Architecture

AI agent functionality MUST be packaged as LangGraph tools.

- Each discrete capability (create slide, add text, insert image, etc.) MUST be implemented as a standalone LangGraph tool
- Tools MUST have clear input/output contracts with typed schemas
- Tools MUST be composable, allowing the agent to chain operations
- Tools MUST handle errors gracefully and provide meaningful feedback to the agent
- Tool documentation MUST include examples of usage patterns

**Rationale**: LangGraph's tool architecture provides a structured way to build AI agents with clear boundaries, testability, and composability. This enables the agent to reason about and execute slide generation tasks effectively.

### III. UV Package Management

Python dependencies MUST be managed using UV.

- All package installations MUST use `uv pip install` or `uv add`
- Virtual environments MUST be created and managed with `uv venv`
- The `pyproject.toml` file MUST be the single source of truth for dependencies
- Lock files MUST be maintained and committed to ensure reproducible builds
- UV MUST be documented as a prerequisite in setup instructions

**Rationale**: UV provides fast, reliable Python package management with excellent dependency resolution. Standardizing on UV ensures consistent development environments and reduces setup friction.

### IV. Rapid Prototyping Over Perfection

Development velocity MUST be prioritized to achieve working prototypes quickly.

- Working code that demonstrates value MUST be prioritized over comprehensive test coverage
- Manual testing and validation MUST be acceptable for initial iterations
- Documentation MUST be minimal but sufficient (focus on setup and key usage patterns)
- Refactoring and optimization MUST be deferred until core functionality is proven
- Technical debt MUST be tracked but not block initial delivery

**Rationale**: Hackathon context demands speed to market. Rapid iteration allows for faster feedback, learning, and course correction. Quality improvements can be layered on top of working prototypes.

### V. Simplicity and YAGNI (You Aren't Gonna Need It)

Implementations MUST start simple and add complexity only when proven necessary.

- Avoid abstractions, frameworks, or patterns until a concrete need emerges
- Solve the immediate problem with the simplest code that works
- Prefer direct implementation over configurable/generic solutions initially
- Question every dependency: "Do we need this now?"
- Resist the urge to build for hypothetical future requirements

**Rationale**: Premature abstraction and over-engineering slow development and increase cognitive load. Simple code is easier to understand, debug, and modify. Complexity can be added incrementally when justified by real requirements.

## Development Workflow

### Prototyping Process

1. **Spike & Validate**: Build the minimal code to validate an approach or integrate a capability
2. **Manual Test**: Verify functionality works through hands-on testing (Jupyter notebooks, CLI runs, etc.)
3. **Document Minimally**: Add README sections or inline comments explaining setup and key usage
4. **Iterate**: Refine based on feedback, adding structure only as patterns emerge
5. **Track Debt**: Note areas for future improvement (tests, error handling, refactoring) but don't block delivery

### Code Review

- Focus reviews on correctness, security (especially API credentials), and clarity
- Accept pragmatic shortcuts documented as technical debt
- Prioritize getting working code merged over perfect code blocked in review

### Version Control

- Commit frequently with descriptive messages
- Use feature branches for discrete capabilities
- Merge to main when functionality is demonstrated working
- Tag releases when milestones are achieved (e.g., "first working slide generation")

## Governance

### Amendment Process

1. Propose changes to this constitution via pull request with rationale
2. Discuss trade-offs and alignment with project goals
3. Require explicit approval before merging constitutional changes
4. Update `CONSTITUTION_VERSION` following semantic versioning rules
5. Update dependent templates to reflect constitutional changes

### Versioning Policy

- **MAJOR**: Backward-incompatible changes to core principles (e.g., removing LangGraph requirement)
- **MINOR**: New principle added or significant expansion of existing guidance
- **PATCH**: Clarifications, wording improvements, non-semantic refinements

### Compliance

- All feature specifications MUST reference this constitution's principles
- Implementation plans MUST include a "Constitution Check" validating alignment
- Violations of non-negotiable principles (API integration, LangGraph tools, UV usage) MUST be justified or rejected
- Rapid prototyping principle MUST override perfectionism in time-constrained contexts

**Version**: 1.0.0 | **Ratified**: 2025-11-15 | **Last Amended**: 2025-11-15
