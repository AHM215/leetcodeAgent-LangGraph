"""
Strategy planning node for the LangGraph workflow.

This module contains node functions that handle algorithmic strategy selection
in the workflow. It integrates with the StrategyPlannerAgent to choose optimal
approaches based on problem characteristics.
"""

from typing import Any

from agents.strategy_planner import StrategyPlannerAgent
from config.logging import get_logger
from state.models import ProblemDescription
from state.schemas import LeetCodeState

logger = get_logger(__name__)


def plan_strategy(state: LeetCodeState) -> dict[str, Any]:
    """Node that plans the strategy for solving the LeetCode problem"""
    planner = StrategyPlannerAgent()

    strategy: ProblemDescription = planner.plan_strategy(analysis=state["analysis"])
    # update state with strategy results
    state["strategy"] = strategy
    state["status"] = "strategized"

    return {**state, "strategy": strategy.content, "status": "strategized"}
