"""
Code generation node for the LangGraph workflow.

This module contains node functions that handle code generation in the workflow.
It integrates with the CodeWriterAgent to produce executable code solutions
based on problem analysis and selected strategies.
"""

from typing import Any

from agents.code_writer import CodeWriterAgent
from config.logging import get_logger
from state.schemas import LeetCodeState

logger = get_logger(__name__)


def write_code(state: LeetCodeState) -> dict[str, Any]:
    """Node that writes code for the LeetCode problem"""
    writer = CodeWriterAgent()

    code: str = writer.write_code(
        analysis=state["analysis"],
        strategy=state["strategy"],
        error_feedback=state["errors"],
        leetcode_template=state["template"],
        code_lang=state["code_lang"],
    )

    return {**state, "generated_code": code.content, "status": "coded"}
