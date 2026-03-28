"""
Problem analysis node for the LangGraph workflow.

This module contains node functions that handle problem analysis in the workflow.
It integrates with the ProblemAnalystAgent to extract structured information
from raw problem descriptions.
"""

from typing import Any

from agents.problem_analyst import ProblemAnalystAgent
from config.logging import get_logger
from state.models import ProblemDescription
from state.schemas import LeetCodeState

logger = get_logger(__name__)


def analyze_problem(state: LeetCodeState) -> dict[str, Any]:
    """Node that analyzes the LeetCode problem"""
    analyst = ProblemAnalystAgent()

    analysis: ProblemDescription = analyst.analyze(description=state["description"])

    # Return updated state
    return {**state, "analysis": analysis.content, "status": "analyzed"}
