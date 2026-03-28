"""
Problem analysis agent for LeetCode problem understanding.

This module contains the ProblemAnalystAgent class that analyzes LeetCode problem
descriptions and extracts structured information including input/output formats,
constraints, examples, and key problem characteristics needed for strategy selection.
"""

from langchain_core.exceptions import OutputParserException
from langchain_core.messages import HumanMessage, SystemMessage

from agents.base_agent import BaseAgent
from config.logging import get_logger
from prompts.analysis_prompts import PROBLEM_ANALYSIS_PROMPT
from state.models import ProblemDescription

logger = get_logger(__name__)


class ProblemAnalystAgent(BaseAgent):
    """
    Agent specialized in analyzing and understanding LeetCode problems.

    This agent processes raw problem descriptions and extracts structured information
    including input/output formats, constraints, examples, difficulty assessment,
    and algorithmic topics. The analysis provides the foundation for strategy
    selection and code generation.
    """

    def analyze(self, description: str) -> ProblemDescription:
        """Analyze a problem and extract structured information"""

        prompt = PROBLEM_ANALYSIS_PROMPT.format(description=description)
        messages = [
            SystemMessage(content="You are a JSON API. Return ONLY valid JSON, no markdown."),
            HumanMessage(content=prompt),
        ]

        # self.llm already has structured output configured
        try:
            result = self.llm.invoke(messages)
            return result  # This will be a ProblemDescription instance
        except OutputParserException as e:
            if self.debug:
                print("\n" + "=" * 80)
                print("🔍 DEBUG: OUTPUT PARSING FAILED")
                print("=" * 80)
                print("📝 RAW LLM OUTPUT:")
                print("-" * 80)
                print(e)
                print("-" * 80)
                print("❌ ERROR:", str(e))
                print("=" * 80 + "\n")
            raise
