from state.schemas import LeetCodeState
from agents.code_writer import CodeWriterAgent
from state.models import ProblemDescription

def write_code(state: LeetCodeState) -> LeetCodeState:
    """Node that writes code for the LeetCode problem"""
    writer = CodeWriterAgent()

    code: str = writer.write_code(
        analysis=state["analysis"],
        strategy=state["strategy"],
        error_feedback=state["errors"],
        leetcode_template=state["template"],
        code_lang=state["code_lang"]
    )
    

    return {
        **state,
        "generated_code": code.content,
        "status": "coded"
    }

