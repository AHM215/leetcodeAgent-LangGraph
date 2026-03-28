from agents.base_agent import BaseAgent
from prompts.analysis_prompts import PROBLEM_ANALYSIS_PROMPT
from state.models import ProblemDescription
from langchain_core.exceptions import OutputParserException
from langchain_core.messages import SystemMessage, HumanMessage


class ProblemAnalystAgent(BaseAgent):
    """Agent specialized in analyzing LeetCode problems"""
    
    def analyze(self, description: str) -> ProblemDescription:
        """Analyze a problem and extract structured information"""
        
        prompt = PROBLEM_ANALYSIS_PROMPT.format(
            description=description
        )
        messages = [
        SystemMessage(content="You are a JSON API. Return ONLY valid JSON, no markdown."),
        HumanMessage(content=prompt)
        ]
        
        # self.llm already has structured output configured
        try:
            result = self.llm.invoke(messages)
            return result  # This will be a ProblemDescription instance
        except OutputParserException as e:
            if self.debug:
                print("\n" + "=" * 80)
                print("🔍 DEBUG: OUTPUT PARSING FAILED")
                print("=" * 80)
                print("📝 RAW LLM OUTPUT:")
                print("-" * 80)
                print(e)
                print("-" * 80)
                print("❌ ERROR:", str(e))
                print("=" * 80 + "\n")
            raise
