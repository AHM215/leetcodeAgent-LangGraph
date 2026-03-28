from agents.base_agent import BaseAgent
from prompts.coding_prompts import CODING_PROMPT
from state.models import ProblemDescription, StrategyOutput

class CodeWriterAgent(BaseAgent):
    """Agent specialized in writing code for LeetCode problems"""

    def write_code(self, analysis: ProblemDescription, strategy: StrategyOutput, error_feedback: str = "", leetcode_template: str = "", code_lang: str = "") -> str:
        """Write code based on the problem analysis and strategy"""

        prompt = CODING_PROMPT.format(
            leetcode_template=leetcode_template,
            strategy=str(strategy),
            analysis=str(analysis),
            code_lang=code_lang,
            error_feedback=error_feedback
        )
        
        # Generate code without markdown formatting
        code = self.llm.invoke(prompt)
        
        return code