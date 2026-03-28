from state.schemas import LeetCodeState
from agents.problem_analyst import ProblemAnalystAgent
from state.models import ProblemDescription

def analyze_problem(state: LeetCodeState) -> LeetCodeState:
    """Node that analyzes the LeetCode problem"""
    analyst = ProblemAnalystAgent()
    
    analysis: ProblemDescription = analyst.analyze(
        description=state["description"]
    )
    
    # Return updated state
    return {
        **state,
        "analysis": analysis.content,
        "status": "analyzed"
    }