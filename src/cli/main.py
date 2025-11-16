"""Command-line interface for the AI Slides Agent."""

import sys
import argparse
from pathlib import Path

from ..agent.graph import invoke_agent


def main():
    """
    Main CLI entry point for the AI Slides Agent.

    Usage:
        python -m src.cli.main "Create a presentation about Python"
        python -m src.cli.main "Add a slide about list comprehensions"
    """
    parser = argparse.ArgumentParser(
        description="AI Slides Agent - Create and edit Google Slides presentations with natural language",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python -m src.cli.main "Create a 5-slide pitch deck about renewable energy"
  python -m src.cli.main "Create a presentation about machine learning with introduction, applications, and conclusion slides"
  python -m src.cli.main "Make a sales presentation for Q4 results"

Environment Variables:
  ANTHROPIC_API_KEY  - Required for Claude (default LLM)
  OPENAI_API_KEY     - Required if using OpenAI
  LLM_PROVIDER       - Set to 'anthropic' or 'openai' (default: anthropic)

Note: Ensure you have run the authentication flow first:
  python -m src.slides_api.auth
        """
    )

    parser.add_argument(
        "request",
        type=str,
        nargs="?",
        help="Natural language instruction for creating or editing a presentation"
    )

    parser.add_argument(
        "--verbose",
        "-v",
        action="store_true",
        help="Show detailed agent execution information"
    )

    args = parser.parse_args()

    # If no request provided, show help
    if not args.request:
        parser.print_help()
        sys.exit(1)

    try:
        print("🎨 AI Slides Agent")
        print("=" * 60)
        print(f"Request: {args.request}")
        print("=" * 60)
        print()

        # Invoke the agent
        print("🤖 Agent is working...")
        result = invoke_agent(args.request)

        # Display results
        print("\n" + "=" * 60)
        print("✅ Completed!")
        print("=" * 60)

        # Show presentation details if available
        if result.get("current_presentation_id"):
            print(f"\n📊 Presentation ID: {result['current_presentation_id']}")
            print(f"🔗 URL: {result['current_presentation_url']}")
            print("\n💡 Open the URL above to view your presentation in Google Slides!")
        else:
            # Extract final message from agent
            messages = result.get("messages", [])
            if messages:
                final_message = messages[-1]
                print(f"\n{final_message.content}")

        # Verbose output
        if args.verbose:
            print("\n" + "-" * 60)
            print("Detailed Execution Log:")
            print("-" * 60)
            for i, message in enumerate(result.get("messages", []), 1):
                msg_type = type(message).__name__
                content = getattr(message, "content", str(message))
                print(f"\n[{i}] {msg_type}:")
                print(f"    {content[:200]}..." if len(str(content)) > 200 else f"    {content}")

        print()

    except ValueError as e:
        print(f"\n❌ Configuration Error: {e}", file=sys.stderr)
        print("\nPlease ensure you have set the required environment variables.", file=sys.stderr)
        print("See --help for more information.", file=sys.stderr)
        sys.exit(1)

    except Exception as e:
        print(f"\n❌ Error: {e}", file=sys.stderr)
        print("\nIf this is an authentication error, try running:", file=sys.stderr)
        print("  python -m src.slides_api.auth", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
