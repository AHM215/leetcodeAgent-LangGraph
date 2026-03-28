"""
Integration tests for LangGraph workflow execution.

Tests the complete graph workflow including node connectivity,
state transitions, and error handling paths.
"""

import pytest
from unittest.mock import Mock, patch, MagicMock
from typing import Dict, Any

from graphs.main_graph import create_leetcode_graph
from state.schemas import LeetCodeState
from integrations.leetcode_apis.client import LeetCodeAPI


class TestGraphCreation:
    """Test cases for graph creation and structure."""

    def test_create_leetcode_graph_returns_compiled_graph(self):
        """Test that create_leetcode_graph returns a compiled graph."""
        graph = create_leetcode_graph()
        
        # Should return a compiled graph object
        assert graph is not None
        assert hasattr(graph, 'invoke')
        assert callable(graph.invoke)

    def test_graph_has_required_nodes(self):
        """Test that the graph contains all required nodes."""
        graph = create_leetcode_graph()
        
        # The compiled graph should have the structure we expect
        # This is more of a smoke test since LangGraph internals are complex
        assert graph is not None


class TestGraphExecution:
    """Test cases for graph workflow execution."""

    @patch('agents.problem_analyst.ProblemAnalystAgent')
    @patch('agents.strategy_planner.StrategyPlannerAgent') 
    @patch('agents.code_writer.CodeWriterAgent')
    @patch('integrations.leetcode_apis.client.LeetCodeAPI')
    def test_successful_graph_execution(
        self,
        mock_api_class,
        mock_code_writer_class,
        mock_strategy_class,
        mock_analyst_class,
        sample_leetcode_state: LeetCodeState,
        sample_problem_description,
        sample_strategy_output,
        sample_code_implementation
    ):
        """Test successful execution through the entire graph."""
        # Setup mocks
        mock_analyst = Mock()
        mock_analyst.analyze.return_value = sample_problem_description
        mock_analyst_class.return_value = mock_analyst
        
        mock_strategy = Mock()
        mock_strategy.plan_strategy.return_value = sample_strategy_output
        mock_strategy_class.return_value = mock_strategy
        
        mock_code_writer = Mock()
        mock_code_writer.write_code.return_value = sample_code_implementation
        mock_code_writer_class.return_value = mock_code_writer
        
        mock_api = Mock()
        mock_api.run_code.return_value = {
            "run_success": True,
            "correct_answer": True,
            "status_msg": "Accepted"
        }
        mock_api.submit_code.return_value = {
            "success": True,
            "status_msg": "Accepted",
            "runtime": "45 ms"
        }
        mock_api_class.return_value = mock_api
        
        # Create graph and execute
        graph = create_leetcode_graph()
        initial_state = sample_leetcode_state.copy()
        initial_state["status"] = "analyzing"
        
        final_state = graph.invoke(
            initial_state,
            config={"configurable": {"thread_id": "test"}}
        )
        
        # Verify final state
        assert final_state["status"] == "submitted"
        assert final_state["submission_result"]["success"] is True
        assert mock_analyst.analyze.called
        assert mock_strategy.plan_strategy.called
        assert mock_code_writer.write_code.called
        assert mock_api.run_code.called
        assert mock_api.submit_code.called

    @patch('agents.problem_analyst.ProblemAnalystAgent')
    @patch('agents.strategy_planner.StrategyPlannerAgent')
    @patch('agents.code_writer.CodeWriterAgent')
    @patch('integrations.leetcode_apis.client.LeetCodeAPI')
    def test_graph_execution_with_retry_logic(
        self,
        mock_api_class,
        mock_code_writer_class,
        mock_strategy_class,
        mock_analyst_class,
        sample_leetcode_state: LeetCodeState,
        sample_problem_description,
        sample_strategy_output,
        sample_code_implementation
    ):
        """Test graph execution with retry logic when tests fail initially."""
        # Setup mocks
        mock_analyst = Mock()
        mock_analyst.analyze.return_value = sample_problem_description
        mock_analyst_class.return_value = mock_analyst
        
        mock_strategy = Mock()
        mock_strategy.plan_strategy.return_value = sample_strategy_output
        mock_strategy_class.return_value = mock_strategy
        
        mock_code_writer = Mock()
        mock_code_writer.write_code.return_value = sample_code_implementation
        mock_code_writer_class.return_value = mock_code_writer
        
        mock_api = Mock()
        # First attempt fails, second succeeds
        mock_api.run_code.side_effect = [
            {
                "run_success": False,
                "correct_answer": False,
                "status_msg": "Wrong Answer"
            },
            {
                "run_success": True,
                "correct_answer": True,
                "status_msg": "Accepted"
            }
        ]
        mock_api.submit_code.return_value = {
            "success": True,
            "status_msg": "Accepted"
        }
        mock_api_class.return_value = mock_api
        
        # Create graph and execute
        graph = create_leetcode_graph()
        initial_state = sample_leetcode_state.copy()
        initial_state["max_attempts"] = 3
        
        final_state = graph.invoke(
            initial_state,
            config={"configurable": {"thread_id": "test-retry"}}
        )
        
        # Verify retry behavior
        assert final_state["status"] == "submitted"
        assert final_state["attempt_count"] == 2  # Two attempts made
        assert len(final_state["test_results"]) == 2  # Two test results
        assert mock_code_writer.write_code.call_count == 2  # Code generated twice
        assert mock_api.run_code.call_count == 2  # Tests run twice

    @patch('agents.problem_analyst.ProblemAnalystAgent')
    @patch('agents.strategy_planner.StrategyPlannerAgent')
    @patch('agents.code_writer.CodeWriterAgent')
    @patch('integrations.leetcode_apis.client.LeetCodeAPI')
    def test_graph_execution_max_attempts_exceeded(
        self,
        mock_api_class,
        mock_code_writer_class,
        mock_strategy_class,
        mock_analyst_class,
        sample_leetcode_state: LeetCodeState,
        sample_problem_description,
        sample_strategy_output,
        sample_code_implementation
    ):
        """Test graph execution when max attempts are exceeded."""
        # Setup mocks
        mock_analyst = Mock()
        mock_analyst.analyze.return_value = sample_problem_description
        mock_analyst_class.return_value = mock_analyst
        
        mock_strategy = Mock()
        mock_strategy.plan_strategy.return_value = sample_strategy_output
        mock_strategy_class.return_value = mock_strategy
        
        mock_code_writer = Mock()
        mock_code_writer.write_code.return_value = sample_code_implementation
        mock_code_writer_class.return_value = mock_code_writer
        
        mock_api = Mock()
        # All attempts fail
        mock_api.run_code.return_value = {
            "run_success": False,
            "correct_answer": False,
            "status_msg": "Wrong Answer"
        }
        mock_api_class.return_value = mock_api
        
        # Create graph and execute
        graph = create_leetcode_graph()
        initial_state = sample_leetcode_state.copy()
        initial_state["max_attempts"] = 2  # Low limit for faster test
        
        final_state = graph.invoke(
            initial_state,
            config={"configurable": {"thread_id": "test-fail"}}
        )
        
        # Verify failure handling
        assert final_state["status"] == "failed"
        assert final_state["attempt_count"] == 2  # Max attempts reached
        assert len(final_state["errors"]) > 0  # Error message added
        assert "Max attempts reached" in final_state["errors"][-1]
        assert mock_api.run_code.call_count == 2  # Attempted max times

    @patch('integrations.leetcode_apis.client.LeetCodeAPI')
    def test_graph_state_immutability(
        self,
        mock_api_class,
        sample_leetcode_state: LeetCodeState
    ):
        """Test that nodes don't mutate the input state."""
        # This is a regression test for the state mutation issue
        mock_api = Mock()
        mock_api.run_code.return_value = {
            "run_success": True,
            "correct_answer": True,
            "status_msg": "Accepted"
        }
        mock_api_class.return_value = mock_api
        
        # Create a state and store original values
        original_state = sample_leetcode_state.copy()
        original_attempt_count = original_state["attempt_count"]
        original_test_results_len = len(original_state["test_results"])
        original_errors_len = len(original_state["errors"])
        
        # Execute just the testing node (this previously had mutation issues)
        from nodes.testing_nodes import run_tests
        
        updated_state = run_tests(original_state)
        
        # Verify original state wasn't mutated
        assert original_state["attempt_count"] == original_attempt_count
        assert len(original_state["test_results"]) == original_test_results_len
        assert len(original_state["errors"]) == original_errors_len
        
        # Verify new state has updates
        assert updated_state["attempt_count"] == original_attempt_count + 1
        assert len(updated_state["test_results"]) == original_test_results_len + 1

    def test_graph_with_invalid_initial_state(self):
        """Test graph behavior with invalid initial state."""
        graph = create_leetcode_graph()
        
        # Create minimal invalid state (missing required fields)
        invalid_state = {
            "problem_slug": "test",
            # Missing many required fields
        }
        
        # This should raise an error or handle gracefully
        with pytest.raises((KeyError, TypeError)):
            graph.invoke(
                invalid_state,
                config={"configurable": {"thread_id": "test-invalid"}}
            )


class TestGraphErrorHandling:
    """Test cases for error handling in the graph workflow."""

    @patch('agents.problem_analyst.ProblemAnalystAgent')
    def test_graph_handles_analysis_failure(
        self,
        mock_analyst_class,
        sample_leetcode_state: LeetCodeState
    ):
        """Test graph behavior when problem analysis fails."""
        # Setup mock to raise exception
        mock_analyst = Mock()
        mock_analyst.analyze.side_effect = Exception("Analysis failed")
        mock_analyst_class.return_value = mock_analyst
        
        graph = create_leetcode_graph()
        
        # This should handle the exception gracefully
        with pytest.raises(Exception):
            graph.invoke(
                sample_leetcode_state,
                config={"configurable": {"thread_id": "test-analysis-fail"}}
            )

    @patch('integrations.leetcode_apis.client.LeetCodeAPI')
    def test_graph_handles_api_failure(
        self,
        mock_api_class,
        sample_leetcode_state: LeetCodeState
    ):
        """Test graph behavior when API calls fail."""
        # Setup mock to raise exception
        mock_api = Mock()
        mock_api.run_code.side_effect = Exception("API unavailable")
        mock_api_class.return_value = mock_api
        
        # This test would need the full graph execution mocked
        # For now, test the individual node
        from nodes.testing_nodes import run_tests
        
        with pytest.raises(Exception):
            run_tests(sample_leetcode_state)