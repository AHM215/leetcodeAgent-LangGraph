"""
Main LangGraph workflow definition for LeetCode problem solving.

This module creates and configures the primary graph workflow that orchestrates
the problem-solving process from analysis through code generation to submission.
"""

from langgraph.graph import END, StateGraph

from config.logging import get_logger
from edges.conditional import should_retry
from nodes import analysis_nodes, coding_nodes, strategy_nodes, testing_nodes
from state.schemas import LeetCodeState

logger = get_logger(__name__)


def create_leetcode_graph():
    """Create the main LeetCode solver graph"""

    graph = StateGraph(LeetCodeState)

    # Add nodes
    graph.add_node("analyze_problem", analysis_nodes.analyze_problem)
    graph.add_node("plan_strategy", strategy_nodes.plan_strategy)
    graph.add_node("generate_code", coding_nodes.write_code)
    graph.add_node("test_code", testing_nodes.run_tests)
    graph.add_node("submit_solution", testing_nodes.submit_solution)
    graph.add_node("handle_failure", testing_nodes.handle_failure)

    # Add edges
    graph.set_entry_point("analyze_problem")
    graph.add_edge("analyze_problem", "plan_strategy")
    graph.add_edge("plan_strategy", "generate_code")
    graph.add_edge("generate_code", "test_code")

    # Conditional edges
    graph.add_conditional_edges(
        "test_code",
        should_retry,
        {"retry": "generate_code", "submit": "submit_solution", "fail": "handle_failure"},
    )

    graph.add_edge("submit_solution", END)
    graph.add_edge("handle_failure", END)

    return graph.compile(debug=True)
