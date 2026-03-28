"""
Unit tests for state schema validation and data models.

Tests the Pydantic models and TypedDict schemas used throughout
the workflow for data validation and structure.
"""

import pytest
from typing import Dict, Any
from pydantic import ValidationError

from state.models import ProblemDescription, StrategyOutput, CodeImplementation
from state.schemas import LeetCodeState


class TestProblemDescription:
    """Test cases for ProblemDescription Pydantic model."""

    def test_valid_problem_description(self):
        """Test creation of valid ProblemDescription."""
        description = ProblemDescription(
            input_format="Array of integers",
            output_format="Single integer",
            constraints="1 <= n <= 1000",
            examples="Input: [1,2,3], Output: 6",
            description="Sum all elements in array"
        )
        
        assert description.input_format == "Array of integers"
        assert description.output_format == "Single integer"
        assert description.constraints == "1 <= n <= 1000"
        assert description.examples == "Input: [1,2,3], Output: 6"
        assert description.description == "Sum all elements in array"
        assert description.difficulty is None  # Optional field
        assert description.topics is None      # Optional field

    def test_problem_description_with_optional_fields(self):
        """Test ProblemDescription with optional fields."""
        description = ProblemDescription(
            input_format="Array of integers",
            output_format="Single integer",
            constraints="1 <= n <= 1000",
            examples="Input: [1,2,3], Output: 6",
            description="Sum all elements in array",
            difficulty="Easy",
            topics=["Array", "Math"]
        )
        
        assert description.difficulty == "Easy"
        assert description.topics == ["Array", "Math"]

    def test_problem_description_missing_required_field(self):
        """Test that missing required fields raise ValidationError."""
        with pytest.raises(ValidationError) as exc_info:
            ProblemDescription(
                input_format="Array of integers",
                # Missing output_format
                constraints="1 <= n <= 1000",
                examples="Input: [1,2,3], Output: 6",
                description="Sum all elements in array"
            )
        
        assert "output_format" in str(exc_info.value)


class TestStrategyOutput:
    """Test cases for StrategyOutput Pydantic model."""

    def test_valid_strategy_output(self):
        """Test creation of valid StrategyOutput."""
        strategy = StrategyOutput(
            strategy="hash_table",
            reasoning="Hash table provides O(1) lookup"
        )
        
        assert strategy.strategy == "hash_table"
        assert strategy.reasoning == "Hash table provides O(1) lookup"
        assert strategy.time_complexity is None
        assert strategy.space_complexity is None
        assert strategy.alternative_approaches is None

    def test_strategy_output_with_complexity(self):
        """Test StrategyOutput with complexity information."""
        strategy = StrategyOutput(
            strategy="two_pointers",
            reasoning="Two pointers avoid nested loops",
            time_complexity="O(n)",
            space_complexity="O(1)",
            alternative_approaches=["brute_force", "hash_table"]
        )
        
        assert strategy.time_complexity == "O(n)"
        assert strategy.space_complexity == "O(1)"
        assert strategy.alternative_approaches == ["brute_force", "hash_table"]

    def test_strategy_output_missing_required_field(self):
        """Test that missing required fields raise ValidationError."""
        with pytest.raises(ValidationError) as exc_info:
            StrategyOutput(
                strategy="hash_table"
                # Missing reasoning
            )
        
        assert "reasoning" in str(exc_info.value)


class TestCodeImplementation:
    """Test cases for CodeImplementation Pydantic model."""

    def test_valid_code_implementation(self):
        """Test creation of valid CodeImplementation."""
        code_impl = CodeImplementation(
            code="def solution():\n    return 42"
        )
        
        assert code_impl.code == "def solution():\n    return 42"

    def test_code_implementation_empty_code(self):
        """Test CodeImplementation with empty code."""
        code_impl = CodeImplementation(code="")
        
        assert code_impl.code == ""

    def test_code_implementation_missing_code(self):
        """Test that missing code field raises ValidationError."""
        with pytest.raises(ValidationError) as exc_info:
            CodeImplementation()
        
        assert "code" in str(exc_info.value)


class TestLeetCodeState:
    """Test cases for LeetCodeState TypedDict schema."""

    def test_valid_leetcode_state_creation(self, sample_leetcode_state: LeetCodeState):
        """Test creation of valid LeetCodeState."""
        state = sample_leetcode_state
        
        # Test required fields
        assert state["problem_slug"] == "two-sum"
        assert state["problem_id"] == "1"
        assert state["description"] is not None
        assert state["code_lang"] == "python3"
        assert state["template"] is not None
        
        # Test workflow fields
        assert state["attempt_count"] == 0
        assert state["max_attempts"] == 3
        assert state["test_results"] == []
        assert state["errors"] == []
        assert state["status"] == "analyzing"

    def test_leetcode_state_status_transitions(self, sample_leetcode_state: LeetCodeState):
        """Test valid status transitions."""
        valid_statuses = [
            "analyzing", "analyzed", "planning", "planned",
            "coding", "coded", "testing", "tested",
            "submitted", "failed"
        ]
        
        state = sample_leetcode_state
        
        for status in valid_statuses:
            state["status"] = status
            assert state["status"] == status

    def test_leetcode_state_accumulator_fields(self, sample_leetcode_state: LeetCodeState):
        """Test that accumulator fields work correctly."""
        state = sample_leetcode_state
        
        # Test test_results accumulation
        state["test_results"].append({"result": "pass"})
        state["test_results"].append({"result": "fail"})
        assert len(state["test_results"]) == 2
        
        # Test errors accumulation
        state["errors"].append("Error 1")
        state["errors"].append("Error 2")
        assert len(state["errors"]) == 2
        assert state["errors"] == ["Error 1", "Error 2"]

    def test_leetcode_state_optional_fields(self, sample_leetcode_state: LeetCodeState):
        """Test optional fields in LeetCodeState."""
        state = sample_leetcode_state
        
        # Optional fields should be None initially
        assert state["submission_result"] is None
        
        # Should be able to set optional fields
        state["submission_result"] = {"status": "accepted"}
        assert state["submission_result"]["status"] == "accepted"

    @pytest.mark.parametrize("attempt_count,max_attempts,valid", [
        (0, 3, True),   # Initial state
        (1, 3, True),   # In progress
        (3, 3, True),   # At limit
        (4, 3, False),  # Over limit (should be caught by business logic)
    ])
    def test_leetcode_state_attempt_boundaries(
        self,
        sample_leetcode_state: LeetCodeState,
        attempt_count: int,
        max_attempts: int,
        valid: bool
    ):
        """Test attempt count boundaries."""
        state = sample_leetcode_state
        state["attempt_count"] = attempt_count
        state["max_attempts"] = max_attempts
        
        if valid:
            assert state["attempt_count"] <= state["max_attempts"]
        else:
            # This would be caught by business logic, not schema validation
            assert state["attempt_count"] > state["max_attempts"]