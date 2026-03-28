"""
Pydantic models for structured data in the LeetCode solving workflow.

This module defines the data models used throughout the system for representing
problem analysis, strategy selection, and code generation results. All models
use Pydantic for validation and serialization.
"""

from typing import Optional, List
from pydantic import BaseModel, Field


class ProblemDescription(BaseModel):
    """Structured problem description model"""

    input_format: str = Field(description="Description of input format and data types")
    output_format: str = Field(description="Description of expected output format")
    constraints: str = Field(description="Problem constraints including time/space complexity")
    examples: str = Field(description="Example inputs and outputs with explanations")
    description: str = Field(description="Core problem description and requirements")
    difficulty: Optional[str] = Field(default=None, description="Problem difficulty level")
    topics: Optional[List[str]] = Field(default=None, description="Related algorithmic topics")


class StrategyOutput(BaseModel):
    """Strategy selection model"""

    strategy: str = Field(
        description="Selected algorithmic strategy (e.g., 'two_pointers', 'dynamic_programming')"
    )
    reasoning: str = Field(description="Detailed explanation of why this strategy was chosen")
    time_complexity: Optional[str] = Field(default=None, description="Expected time complexity")
    space_complexity: Optional[str] = Field(default=None, description="Expected space complexity")
    alternative_approaches: Optional[List[str]] = Field(
        default=None, description="Other possible approaches considered"
    )


class CodeImplementation(BaseModel):
    """Code implementation model"""

    code: str = Field(
        description="Complete code implementation following the provided template and strategy"
    )
