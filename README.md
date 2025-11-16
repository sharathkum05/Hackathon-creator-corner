# Hackathon Creator Corner

## AI Slides Agent

An intelligent agent that creates and edits Google Slides presentations using natural language. Built with LangGraph and the Google Slides API, this agent interprets your instructions and autonomously performs presentation operations.

### Features

- **Create presentations from natural language descriptions** - Just describe what you want and the agent will generate complete presentations
- **Edit existing presentations** - Modify slides, update text, delete slides, and reorganize content
- **Multi-step workflows** - Maintain context across multiple commands in a conversation

### Getting Started

For setup instructions and usage examples, see [specs/001-slides-agent/quickstart.md](specs/001-slides-agent/quickstart.md)

### Project Structure

- `src/` - Main source code
  - `agent/` - LangGraph agent implementation
  - `tools/` - Google Slides operation tools
  - `slides_api/` - Google Slides API client and authentication
  - `cli/` - Command-line interface
- `notebooks/` - Jupyter notebook demos
- `specs/` - Feature specifications and documentation

