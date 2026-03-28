"""
Conditional edge logic for LangGraph workflow routing.

This module contains functions that determine the next node in the graph workflow
based on the current state. It implements the retry logic and decision points
for the LeetCode problem-solving process.
"""

from config.logging import get_logger
from state.schemas import LeetCodeState

logger = get_logger(__name__)


def should_retry(state: LeetCodeState) -> str:
    """Determine if we should retry code generation"""

    last_test = state["test_results"][-1] if state["test_results"] else {}

    # Check if tests passed
    if last_test.get("run_success") and last_test.get("correct_answer"):
        return "submit"

    # Check max attempts
    if state["attempt_count"] >= state["max_attempts"]:
        return "fail"

    # Retry with feedback
    return "retry"
