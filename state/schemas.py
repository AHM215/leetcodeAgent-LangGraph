"""
State schema definitions for the LangGraph workflow.

This module defines the TypedDict schemas that represent the state throughout
the LeetCode problem-solving workflow. The state is passed between nodes and
tracks all information from problem analysis through code submission.
"""

from operator import add
from typing import Annotated, TypedDict

from state.models import ProblemDescription, StrategyOutput


class LeetCodeState(TypedDict):
    # Problem info
    problem_slug: str
    problem_id: str
    description: str
    code_lang: str
    template: str

    # Analysis results
    analysis: ProblemDescription | None
    strategy: StrategyOutput | None

    # Code generation
    generated_code: str
    attempt_count: int
    max_attempts: int

    # Testing & submission
    test_results: Annotated[list, add]  # Accumulate test results
    submission_result: dict | None

    # Error handling
    errors: Annotated[list, add]  # Accumulate errors
    status: str  # "analyzing", "coding", "testing", "submitted", "failed"
