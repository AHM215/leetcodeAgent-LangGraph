"""
Code generation agent for LeetCode problem solving.

This module contains the CodeWriterAgent class that generates code implementations
based on problem analysis and selected algorithmic strategies. It takes structured
input from the analysis and strategy phases and produces executable code solutions.
"""

from agents.base_agent import BaseAgent
from config.logging import get_logger
from prompts.coding_prompts import CODING_PROMPT
from state.models import CodeImplementation, ProblemDescription, StrategyOutput

logger = get_logger(__name__)


class CodeWriterAgent(BaseAgent):
    """
    Agent specialized in generating code implementations for LeetCode problems.

    This agent takes the structured problem analysis and selected strategy as input
    and generates executable code that follows the LeetCode template format. It can
    incorporate error feedback from previous attempts to improve the solution.
    """

    def write_code(
        self,
        analysis: ProblemDescription,
        strategy: StrategyOutput,
        error_feedback: str = "",
        leetcode_template: str = "",
        code_lang: str = "",
    ) -> CodeImplementation:
        """Write code based on the problem analysis and strategy"""

        prompt = CODING_PROMPT.format(
            leetcode_template=leetcode_template,
            strategy=str(strategy),
            analysis=str(analysis),
            code_lang=code_lang,
            error_feedback=error_feedback,
        )

        # Generate code without markdown formatting
        code = self.llm.invoke(prompt)

        return code
