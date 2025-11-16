"""LangGraph agent for Google Slides operations."""

import os
from typing import Literal

from langchain_anthropic import ChatAnthropic
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode

from .state import AgentState
from ..tools.create import create_presentation, add_slide, insert_text
from ..tools.query import get_presentation_info


# System prompt for the agent
SYSTEM_PROMPT = """You are an AI assistant that helps users create and edit Google Slides presentations.

Your capabilities:
1. Create new presentations with titles
2. Add slides with various layouts (BLANK, TITLE, BODY, TITLE_AND_BODY, TITLE_AND_TWO_COLUMNS, TITLE_ONLY)
3. Insert text into slides
4. Query presentation information to understand structure

When creating presentations:
- Start by creating the presentation with create_presentation
- Add slides one at a time with add_slide
- Use get_presentation_info to understand the slide structure and find element IDs
- Insert text into slides using the element IDs from get_presentation_info

Available layouts:
- BLANK: Empty slide
- TITLE: Title slide with large title and subtitle placeholders
- BODY: Title and body content
- TITLE_AND_BODY: Title at top with content area
- TITLE_AND_TWO_COLUMNS: Title with two content columns
- TITLE_ONLY: Just a title, no body
- SECTION_HEADER: Section divider slide

Important notes:
- After creating a presentation, the presentation_id is stored in the state
- When adding slides, use get_presentation_info first to understand the structure
- Text can only be inserted into text boxes and shapes, not directly onto slides
- Be creative with slide content based on the user's topic
- For each slide, consider what title and content would be appropriate

Your goal is to create high-quality, well-structured presentations that match the user's request.
"""


def create_llm():
    """
    Create and configure the LLM for the agent.

    Returns:
        Configured ChatAnthropic or ChatOpenAI instance
    """
    # Check for LLM provider in environment
    llm_provider = os.getenv("LLM_PROVIDER", "anthropic").lower()

    if llm_provider == "anthropic":
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key:
            raise ValueError(
                "ANTHROPIC_API_KEY environment variable must be set. "
                "Get your key from https://console.anthropic.com/"
            )

        return ChatAnthropic(
            model="claude-sonnet-4-5-20250929",
            temperature=0.7,
            api_key=api_key
        )

    elif llm_provider == "openai":
        from langchain_openai import ChatOpenAI

        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError(
                "OPENAI_API_KEY environment variable must be set. "
                "Get your key from https://platform.openai.com/"
            )

        return ChatOpenAI(
            model="gpt-4-turbo-preview",
            temperature=0.7,
            api_key=api_key
        )

    else:
        raise ValueError(
            f"Unsupported LLM provider: {llm_provider}. "
            "Supported providers: anthropic, openai"
        )


def agent_node(state: AgentState) -> AgentState:
    """
    Agent node that decides which tools to call or whether to end.

    Args:
        state: Current agent state

    Returns:
        Updated state with agent's decision
    """
    llm = create_llm()

    # Bind tools to the LLM
    tools = [create_presentation, add_slide, insert_text, get_presentation_info]
    llm_with_tools = llm.bind_tools(tools)

    # Prepare messages for the LLM
    messages = [SystemMessage(content=SYSTEM_PROMPT)]

    # Add context about current presentation if available
    if state.get("current_presentation_id"):
        context_msg = (
            f"Current presentation ID: {state['current_presentation_id']}\n"
            f"URL: {state['current_presentation_url']}\n"
            "You can reference this presentation in follow-up operations."
        )
        messages.append(SystemMessage(content=context_msg))

    # Add conversation history
    messages.extend(state["messages"])

    # Get LLM response
    response = llm_with_tools.invoke(messages)

    # Return updated state with new message
    return {"messages": [response]}


def tool_node_wrapper(state: AgentState) -> AgentState:
    """
    Wrapper for tool execution that updates presentation context.

    Args:
        state: Current agent state

    Returns:
        Updated state with tool results and context
    """
    # Create the tool node
    tools = [create_presentation, add_slide, insert_text, get_presentation_info]
    tool_node = ToolNode(tools)

    # Execute tools
    result = tool_node.invoke(state)

    # Check if any tool was create_presentation and update state
    for message in result.get("messages", []):
        if isinstance(message, ToolMessage):
            # Parse the tool result to check if it's a create_presentation result
            try:
                import json
                tool_output = json.loads(message.content) if isinstance(message.content, str) else message.content

                # If this was a create_presentation call, update state
                if isinstance(tool_output, dict) and tool_output.get("success"):
                    data = tool_output.get("data", {})
                    if "presentation_id" in data and "url" in data:
                        result["current_presentation_id"] = data["presentation_id"]
                        result["current_presentation_url"] = data["url"]
            except (json.JSONDecodeError, AttributeError, TypeError):
                # If parsing fails, continue without updating state
                pass

    return result


def should_continue(state: AgentState) -> Literal["tools", "end"]:
    """
    Determines whether to continue with tool calls or end the conversation.

    Args:
        state: Current agent state

    Returns:
        "tools" if the agent wants to call tools, "end" otherwise
    """
    last_message = state["messages"][-1]

    # If the last message has tool calls, continue to tools
    if hasattr(last_message, "tool_calls") and last_message.tool_calls:
        return "tools"

    # Otherwise, end the conversation
    return "end"


def create_agent():
    """
    Create the LangGraph agent for Google Slides operations.

    Returns:
        Compiled StateGraph ready for invocation

    Example:
        >>> agent = create_agent()
        >>> result = agent.invoke({
        ...     "messages": [HumanMessage(content="Create a presentation about AI")],
        ...     "user_request": "Create a presentation about AI",
        ...     "current_presentation_id": None,
        ...     "current_presentation_url": None
        ... })
        >>> print(result["current_presentation_url"])
    """
    # Create the graph
    workflow = StateGraph(AgentState)

    # Add nodes
    workflow.add_node("agent", agent_node)
    workflow.add_node("tools", tool_node_wrapper)

    # Set entry point
    workflow.set_entry_point("agent")

    # Add conditional edges
    workflow.add_conditional_edges(
        "agent",
        should_continue,
        {
            "tools": "tools",
            "end": END
        }
    )

    # After tools, always go back to agent
    workflow.add_edge("tools", "agent")

    # Compile the graph
    return workflow.compile()


def invoke_agent(user_request: str) -> dict:
    """
    Convenience function to invoke the agent with a user request.

    Args:
        user_request: Natural language instruction from the user

    Returns:
        Final agent state with presentation details

    Example:
        >>> result = invoke_agent("Create a 3-slide deck about renewable energy")
        >>> print(result["current_presentation_url"])
    """
    agent = create_agent()

    # Initialize state
    initial_state = {
        "messages": [HumanMessage(content=user_request)],
        "user_request": user_request,
        "current_presentation_id": None,
        "current_presentation_url": None
    }

    # Run the agent
    final_state = agent.invoke(
        initial_state,
        config={"recursion_limit": 50}  # Allow up to 50 steps for complex presentations
    )

    return final_state
