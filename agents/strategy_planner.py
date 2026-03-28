"""
Strategy planning agent for algorithmic approach selection.

This module contains the StrategyPlannerAgent class that selects optimal algorithmic
strategies based on problem analysis. It evaluates problem characteristics and
recommends the most appropriate algorithmic approach with complexity analysis.
"""

from langchain_core.messages import HumanMessage, SystemMessage

from agents.base_agent import BaseAgent
from config.logging import get_logger
from prompts.strategy_prompts import STRATEGY_PLANNING_PROMPT
from state.models import ProblemDescription, StrategyOutput

logger = get_logger(__name__)


class StrategyPlannerAgent(BaseAgent):
    """
    Agent specialized in selecting algorithmic strategies for LeetCode problems.

    This agent analyzes problem characteristics and selects the most appropriate
    algorithmic approach. It considers factors like data structures, time/space
    complexity requirements, and problem patterns to recommend optimal strategies.
    """

    def plan_strategy(self, analysis: ProblemDescription) -> StrategyOutput:
        """Plan a strategy based on the problem analysis"""

        prompt = STRATEGY_PLANNING_PROMPT.format(
            analysis=analysis  # Better formatting
        )
        messages = [
            SystemMessage(content="You are a JSON API. Return ONLY valid JSON, no markdown."),
            HumanMessage(content=prompt),
        ]

        # self.llm already configured with structured output
        result = self.llm.invoke(messages)

        return result
