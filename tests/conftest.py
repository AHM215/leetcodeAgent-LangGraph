"""
Pytest configuration and shared fixtures for the test suite.

This module provides common test fixtures including mock state objects,
mock LeetCode API clients, and test data for use across all test modules.
"""

import os
import pytest
from unittest.mock import Mock, MagicMock, patch
from typing import Dict, Any

# Set test environment variables before importing modules
os.environ["LEETCODE_SESSION"] = "test_session_token"
os.environ["LEETCODE_CSRFTOKEN"] = "test_csrf_token"

from state.schemas import LeetCodeState
from state.models import ProblemDescription, StrategyOutput, CodeImplementation


@pytest.fixture
def sample_problem_description() -> ProblemDescription:
    """Sample problem description for testing."""
    return ProblemDescription(
        input_format="Array of integers nums, integer target",
        output_format="Array of two integers representing indices",
        constraints="2 <= nums.length <= 10^4, -10^9 <= nums[i] <= 10^9, Only one valid answer exists",
        examples="Input: nums = [2,7,11,15], target = 9\nOutput: [0,1]\nExplanation: nums[0] + nums[1] = 2 + 7 = 9",
        description="Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.",
        difficulty="Easy",
        topics=["Array", "Hash Table"]
    )


@pytest.fixture
def sample_strategy_output() -> StrategyOutput:
    """Sample strategy output for testing."""
    return StrategyOutput(
        strategy="hash_table",
        reasoning="Use hash table to store complements and find pairs in O(n) time",
        time_complexity="O(n)",
        space_complexity="O(n)",
        alternative_approaches=["brute_force", "two_pointers"]
    )


@pytest.fixture
def sample_code_implementation() -> CodeImplementation:
    """Sample code implementation for testing."""
    return CodeImplementation(
        code="""
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        complement_map = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in complement_map:
                return [complement_map[complement], i]
            complement_map[num] = i
        return []
"""
    )


@pytest.fixture
def sample_leetcode_state(
    sample_problem_description: ProblemDescription,
    sample_strategy_output: StrategyOutput
) -> LeetCodeState:
    """Sample LeetCode state for testing."""
    return LeetCodeState(
        problem_slug="two-sum",
        problem_id="1",
        description="Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.",
        code_lang="python3",
        template="class Solution:\n    def twoSum(self, nums: List[int], target: int) -> List[int]:\n        pass",
        analysis=sample_problem_description,
        strategy=sample_strategy_output,
        generated_code="# Generated code here",
        attempt_count=0,
        max_attempts=3,
        test_results=[],
        submission_result=None,
        errors=[],
        status="analyzing"
    )


@pytest.fixture
def mock_leetcode_api() -> Mock:
    """Mock LeetCode API client for testing."""
    from integrations.leetcode_apis.client import LeetCodeAPI
    mock_api = Mock(spec=LeetCodeAPI)
    
    # Mock successful problem fetch
    mock_api.fetch_problem_plain_text.return_value = (
        "Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.",
        "two-sum"
    )
    
    # Mock successful template generation
    mock_api.generate_template.return_value = "class Solution:\n    def twoSum(self, nums: List[int], target: int) -> List[int]:\n        pass"
    
    # Mock successful code execution
    mock_api.run_code.return_value = {
        "run_success": True,
        "correct_answer": True,
        "status_msg": "Accepted",
        "elapsed_time": 45,
        "memory": "14.2 MB"
    }
    
    # Mock successful code submission
    mock_api.submit_code.return_value = {
        "success": True,
        "status_msg": "Accepted",
        "runtime": "45 ms",
        "memory": "14.2 MB",
        "runtime_percentile": 85.5,
        "memory_percentile": 92.1
    }
    
    return mock_api


@pytest.fixture
def mock_failed_leetcode_api() -> Mock:
    """Mock LeetCode API client that simulates failures."""
    from integrations.leetcode_apis.client import LeetCodeAPI
    mock_api = Mock(spec=LeetCodeAPI)
    
    # Mock failed code execution
    mock_api.run_code.return_value = {
        "run_success": False,
        "correct_answer": False,
        "status_msg": "Wrong Answer",
        "expected_output": "[0,1]",
        "actual_output": "[1,0]",
        "error_message": "Output order is incorrect"
    }
    
    # Mock failed code submission
    mock_api.submit_code.return_value = {
        "success": False,
        "status_msg": "Time Limit Exceeded",
        "runtime": "1000 ms",
        "error_message": "Your solution is too slow"
    }
    
    return mock_api


@pytest.fixture
def mock_llm_response() -> str:
    """Mock LLM response for testing."""
    return """
    {
        "strategy": "hash_table",
        "reasoning": "Hash table provides O(1) lookup time for complements",
        "time_complexity": "O(n)",
        "space_complexity": "O(n)"
    }
    """


@pytest.fixture
def sample_test_cases() -> Dict[str, Any]:
    """Sample test cases for various scenarios."""
    return {
        "valid_url": "https://leetcode.com/problems/two-sum/",
        "invalid_url": "https://invalid-url.com/problem/",
        "problem_content": "Given an array of integers nums and an integer target...",
        "code_template": "class Solution:\n    def twoSum(self, nums, target):\n        pass",
        "test_input": "[2,7,11,15]\n9",
        "expected_output": "[0,1]"
    }


# Pytest configuration
def pytest_configure(config):
    """Configure pytest with custom markers."""
    config.addinivalue_line(
        "markers", "unit: marks tests as unit tests (deselect with '-m \"not unit\"')"
    )
    config.addinivalue_line(
        "markers", "integration: marks tests as integration tests (deselect with '-m \"not integration\"')"
    )
    config.addinivalue_line(
        "markers", "slow: marks tests as slow (deselect with '-m \"not slow\"')"
    )