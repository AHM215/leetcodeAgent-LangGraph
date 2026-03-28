"""
Unit tests for edge logic functions.

Tests the conditional edge functions that determine workflow routing
based on state conditions.
"""

import pytest
from typing import Dict, Any

from edges.conditional import should_retry
from state.schemas import LeetCodeState


class TestShouldRetry:
    """Test cases for the should_retry conditional edge function."""

    def test_should_retry_with_successful_test(self, sample_leetcode_state: LeetCodeState):
        """Test that successful tests lead to submission."""
        # Setup state with successful test result
        state = sample_leetcode_state.copy()
        state["test_results"] = [{
            "run_success": True,
            "correct_answer": True,
            "status_msg": "Accepted"
        }]
        state["attempt_count"] = 1
        
        result = should_retry(state)
        
        assert result == "submit"

    def test_should_retry_with_failed_test_under_max_attempts(self, sample_leetcode_state: LeetCodeState):
        """Test that failed tests under max attempts lead to retry."""
        # Setup state with failed test result
        state = sample_leetcode_state.copy()
        state["test_results"] = [{
            "run_success": False,
            "correct_answer": False,
            "status_msg": "Wrong Answer"
        }]
        state["attempt_count"] = 1
        state["max_attempts"] = 3
        
        result = should_retry(state)
        
        assert result == "retry"

    def test_should_retry_with_failed_test_at_max_attempts(self, sample_leetcode_state: LeetCodeState):
        """Test that failed tests at max attempts lead to failure."""
        # Setup state with failed test result at max attempts
        state = sample_leetcode_state.copy()
        state["test_results"] = [{
            "run_success": False,
            "correct_answer": False,
            "status_msg": "Wrong Answer"
        }]
        state["attempt_count"] = 3
        state["max_attempts"] = 3
        
        result = should_retry(state)
        
        assert result == "fail"

    def test_should_retry_with_empty_test_results(self, sample_leetcode_state: LeetCodeState):
        """Test behavior with empty test results."""
        # Setup state with no test results
        state = sample_leetcode_state.copy()
        state["test_results"] = []
        state["attempt_count"] = 1
        
        result = should_retry(state)
        
        assert result == "retry"

    def test_should_retry_with_partial_success(self, sample_leetcode_state: LeetCodeState):
        """Test behavior with tests that run but give wrong answer."""
        # Setup state with test that runs but is incorrect
        state = sample_leetcode_state.copy()
        state["test_results"] = [{
            "run_success": True,
            "correct_answer": False,
            "status_msg": "Wrong Answer"
        }]
        state["attempt_count"] = 1
        
        result = should_retry(state)
        
        assert result == "retry"

    def test_should_retry_with_runtime_error(self, sample_leetcode_state: LeetCodeState):
        """Test behavior with runtime errors."""
        # Setup state with runtime error
        state = sample_leetcode_state.copy()
        state["test_results"] = [{
            "run_success": False,
            "correct_answer": False,
            "status_msg": "Runtime Error",
            "error_message": "IndexError: list index out of range"
        }]
        state["attempt_count"] = 2
        state["max_attempts"] = 3
        
        result = should_retry(state)
        
        assert result == "retry"

    def test_should_retry_boundary_conditions(self, sample_leetcode_state: LeetCodeState):
        """Test boundary conditions for attempt counting."""
        # Test exactly at max attempts with success
        state = sample_leetcode_state.copy()
        state["test_results"] = [{
            "run_success": True,
            "correct_answer": True,
            "status_msg": "Accepted"
        }]
        state["attempt_count"] = 3
        state["max_attempts"] = 3
        
        result = should_retry(state)
        
        assert result == "submit"

    @pytest.mark.parametrize("attempt_count,max_attempts,expected", [
        (1, 3, "retry"),  # Under limit
        (2, 3, "retry"),  # Under limit
        (3, 3, "fail"),   # At limit
        (4, 3, "fail"),   # Over limit (edge case)
    ])
    def test_should_retry_attempt_limits(
        self, 
        sample_leetcode_state: LeetCodeState,
        attempt_count: int,
        max_attempts: int,
        expected: str
    ):
        """Test various attempt count scenarios."""
        state = sample_leetcode_state.copy()
        state["test_results"] = [{
            "run_success": False,
            "correct_answer": False,
            "status_msg": "Wrong Answer"
        }]
        state["attempt_count"] = attempt_count
        state["max_attempts"] = max_attempts
        
        result = should_retry(state)
        
        assert result == expected