from state.schemas import LeetCodeState
from agents.strategy_planner import StrategyPlannerAgent
from state.models import ProblemDescription

def plan_strategy(state: LeetCodeState) -> LeetCodeState:
    """Node that plans the strategy for solving the LeetCode problem"""
    planner = StrategyPlannerAgent()
    
    strategy: ProblemDescription = planner.plan_strategy(
        analysis=state["analysis"]
    )
    # update state with strategy results
    state["strategy"] = strategy
    state["status"] = "strategized"

    return {
        **state,
        "strategy": strategy.content,
        "status": "strategized"
    }
