from typing import Optional, Dict, Any, List
from pydantic import Field

from pydantic import BaseModel


# Pydantic Models for Structured Output
class ProblemDescription(BaseModel):
    """Structured problem description model"""
    input_format: str = Field(description="Description of input format and data types")
    output_format: str = Field(description="Description of expected output format")
    constraints: str = Field(description="Problem constraints including time/space complexity")
    examples: str = Field(description="Example inputs and outputs with explanations")
    description: str = Field(description="Core problem description and requirements")
    difficulty: Optional[str] = Field(description="Problem difficulty level")
    topics: Optional[List[str]] = Field(description="Related algorithmic topics")



class StrategyOutput(BaseModel):
    """Strategy selection model"""
    strategy: str = Field(description="Selected algorithmic strategy (e.g., 'two_pointers', 'dynamic_programming')")
    reasoning: str = Field(description="Detailed explanation of why this strategy was chosen")
    time_complexity: Optional[str] = Field(description="Expected time complexity")
    space_complexity: Optional[str] = Field(description="Expected space complexity")
    alternative_approaches: Optional[List[str]] = Field(description="Other possible approaches considered")

class CodeImplementation(BaseModel):
    """Code implementation model"""
    code: str = Field(description="Complete code implementation following the provided template and strategy")