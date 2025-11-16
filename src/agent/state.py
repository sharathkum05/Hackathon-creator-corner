"""Agent state schema for LangGraph."""

from typing import Annotated, Sequence
from typing_extensions import TypedDict
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages


class AgentState(TypedDict):
    """
    State maintained throughout agent execution.

    This state is updated by tools and used by the agent for decision-making
    across multiple steps in the conversation.

    Attributes:
        messages: Full LLM conversation history (LangGraph automatically appends to this)
        current_presentation_id: Google Slides presentation ID for the current working presentation
        current_presentation_url: Direct link to the presentation in Google Slides web UI
        user_request: The user's original natural language instruction
    """
    # Conversation history (managed by LangGraph with add_messages reducer)
    messages: Annotated[Sequence[BaseMessage], add_messages]

    # Current presentation context (enables multi-step workflows)
    current_presentation_id: str | None

    # URL to access the current presentation
    current_presentation_url: str | None

    # Original user request for reference
    user_request: str
