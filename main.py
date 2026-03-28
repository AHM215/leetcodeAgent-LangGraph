#!/usr/bin/env python3
"""
LeetCode Agent - LangGraph-based agent for solving LeetCode problems.

This is the main entry point for the LeetCode solving agent. It validates
configuration, initializes the graph workflow, and processes problems.
"""

import re
import sys

from pydantic import ValidationError

from config.logging import get_logger, setup_logging
from graphs.main_graph import create_leetcode_graph
from integrations.leetcode_apis.client import LeetCodeAPI


def validate_configuration() -> None:
    """
    Validate that all required configuration is present.

    Raises:
        SystemExit: If configuration is invalid or missing
    """
    try:
        # Import settings to trigger validation
        from config.settings import settings

        # Validate that credentials are not empty/default
        if not settings.leetcode_session or len(settings.leetcode_session) < 10:
            raise ValueError("LEETCODE_SESSION appears to be empty or invalid")

        if not settings.csrftoken or len(settings.csrftoken) < 10:
            raise ValueError("LEETCODE_CSRFTOKEN appears to be empty or invalid")

        logger.info("Configuration validation passed")

    except ValidationError as e:
        logger.error("Configuration validation failed:")
        for error in e.errors():
            field = error["loc"][0] if error["loc"] else "unknown"
            message = error["msg"]
            logger.error(f"  {field}: {message}")

        logger.error("\nRequired environment variables:")
        logger.error("  LEETCODE_SESSION - Your LeetCode session token")
        logger.error("  LEETCODE_CSRFTOKEN - Your LeetCode CSRF token")
        logger.error("\nSee .env.example for setup instructions")
        sys.exit(1)

    except ValueError as e:
        logger.error(f"Configuration error: {e}")
        logger.error("Please check your .env file and ensure credentials are valid")
        sys.exit(1)


def validate_problem_url(url: str) -> bool:
    """
    Validate that the provided URL is a valid LeetCode problem URL.

    Args:
        url: The URL to validate

    Returns:
        True if valid, False otherwise
    """
    pattern = r"https://leetcode\.com/problems/[a-zA-Z0-9\-]+/?"
    return bool(re.match(pattern, url))


def solve_problem(problem_url: str) -> dict:
    """
    Solve a LeetCode problem using the agent workflow.

    Args:
        problem_url: Full LeetCode problem URL

    Returns:
        Final state dictionary with results

    Raises:
        ValueError: If problem URL is invalid
        RuntimeError: If problem solving fails
    """
    if not validate_problem_url(problem_url):
        raise ValueError(
            f"Invalid LeetCode problem URL: {problem_url}\n"
            "Expected format: https://leetcode.com/problems/problem-name/"
        )

    logger.info(f"Starting to solve problem: {problem_url}")

    try:
        # Initialize components
        client = LeetCodeAPI()
        graph = create_leetcode_graph()

        # Fetch problem data
        logger.info("Fetching problem data...")
        problem_data = client.fetch_problem_plain_text(problem_url)
        problem_description, problem_slug = problem_data

        logger.info(f"Problem slug: {problem_slug}")

        # Generate code template
        logger.info("Generating code template...")
        from config.settings import settings

        template = client.generate_template(problem_slug, settings.default_language)

        # Prepare initial state
        initial_state = {
            "description": problem_description,
            "problem_slug": problem_slug,
            "template": template,
            "code_lang": settings.default_language,
            "attempt_count": 0,
            "max_attempts": settings.max_attempts,
            "test_results": [],
            "errors": [],
            "status": "analyzing",
        }

        logger.info("Starting graph execution...")

        # Run the graph workflow
        final_state = graph.invoke(
            initial_state, config={"configurable": {"thread_id": problem_slug}}
        )

        # Display results
        status = final_state.get("status", "unknown")
        attempts = final_state.get("attempt_count", 0)

        logger.info(f"Workflow completed - Status: {status}, Attempts: {attempts}")

        if final_state.get("submission_result"):
            result = final_state["submission_result"]
            accepted = result.get("status_msg") == "Accepted"
            logger.info(f"Submission result - Accepted: {accepted}")

        return final_state

    except Exception as e:
        logger.error(f"Failed to solve problem: {e}")
        raise RuntimeError(f"Problem solving failed: {e}") from e


def main() -> None:
    """Main entry point for the CLI application."""
    # Setup logging first
    setup_logging(level="INFO")
    global logger
    logger = get_logger(__name__)

    logger.info("LeetCode Agent starting...")

    # Validate configuration
    validate_configuration()

    # Check command line arguments
    if len(sys.argv) != 2:
        logger.error("Usage: python main.py <leetcode_problem_url>")
        logger.error("Example: python main.py 'https://leetcode.com/problems/two-sum/'")
        sys.exit(1)

    problem_url = sys.argv[1]

    try:
        final_state = solve_problem(problem_url)

        # Exit with appropriate code
        status = final_state.get("status", "failed")
        if status == "submitted":
            logger.info("Problem solved successfully!")
            sys.exit(0)
        else:
            logger.warning(f"Problem solving incomplete: {status}")
            sys.exit(1)

    except (ValueError, RuntimeError) as e:
        logger.error(str(e))
        sys.exit(1)
    except KeyboardInterrupt:
        logger.info("Interrupted by user")
        sys.exit(130)
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
