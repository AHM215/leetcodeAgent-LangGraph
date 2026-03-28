from typing import TypedDict, Annotated, Optional
from operator import add
from state.models import ProblemDescription, StrategyOutput

class LeetCodeState(TypedDict):
    # Problem info
    problem_slug: str
    problem_id: str
    description: str
    code_lang: str
    template: str
    
    # Analysis results
    analysis: Optional[ProblemDescription]
    strategy: Optional[StrategyOutput]
    
    # Code generation
    generated_code: str
    attempt_count: int
    max_attempts: int
    
    # Testing & submission
    test_results: Annotated[list, add]  # Accumulate test results
    submission_result: Optional[dict]
    
    # Error handling
    errors: Annotated[list, add]  # Accumulate errors
    status: str  # "analyzing", "coding", "testing", "submitted", "failed"