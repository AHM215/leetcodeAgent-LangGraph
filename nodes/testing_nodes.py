"""
Testing and submission nodes for the LangGraph workflow.

This module contains node functions that handle code testing and submission
in the workflow. It integrates with the LeetCode API to run tests and submit
solutions while maintaining proper state immutability.
"""

from typing import Any

from config.logging import get_logger
from integrations.leetcode_apis.client import LeetCodeAPI
from state.schemas import LeetCodeState

logger = get_logger(__name__)


def run_tests(state: LeetCodeState) -> dict[str, Any]:
    """
    Node that executes code in the LeetCode environment.

    Args:
        state: Current workflow state

    Returns:
        Updated state with test results and incremented attempt count
    """
    logger.info(f"Running tests for problem: {state['problem_slug']}")

    client = LeetCodeAPI()
    output = client.run_code(state["problem_slug"], state["code_lang"], state["generated_code"])

    # Increment attempt count
    new_attempt_count = state["attempt_count"] + 1

    # Append test results to existing list
    new_test_results = state["test_results"] + [output]

    logger.info(f"Test completed - attempt {new_attempt_count}/{state['max_attempts']}")

    return {
        **state,
        "test_results": new_test_results,
        "attempt_count": new_attempt_count,
        "status": "tested",
    }


def submit_solution(state: LeetCodeState) -> dict[str, Any]:
    """
    Node that submits code to LeetCode.

    Args:
        state: Current workflow state

    Returns:
        Updated state with submission results and final status
    """
    logger.info(f"Submitting solution for problem: {state['problem_slug']}")

    client = LeetCodeAPI()
    result = client.submit_code(state["problem_slug"], state["code_lang"], state["generated_code"])

    # Determine final status based on submission result
    final_status = "submitted" if result.get("success") else "failed"

    logger.info(f"Submission completed with status: {final_status}")

    return {**state, "submission_result": result, "status": final_status}


def handle_failure(state: LeetCodeState) -> dict[str, Any]:
    """
    Node that handles failure after max attempts.

    Args:
        state: Current workflow state

    Returns:
        Updated state with failure status and error information
    """
    logger.warning(
        f"Max attempts ({state['max_attempts']}) reached for problem: {state['problem_slug']}"
    )

    # Add failure message to existing errors
    failure_message = "Max attempts reached without passing tests."
    new_errors = state["errors"] + [failure_message]

    return {**state, "errors": new_errors, "status": "failed"}
