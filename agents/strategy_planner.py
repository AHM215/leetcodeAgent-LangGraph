from agents.base_agent import BaseAgent
from prompts.strategy_prompts import STRATEGY_PLANNING_PROMPT
from state.models import ProblemDescription, StrategyOutput
from langchain_core.exceptions import OutputParserException
from langchain_core.messages import SystemMessage, HumanMessage 

class StrategyPlannerAgent(BaseAgent):
    """Agent specialized in planning strategies for LeetCode problems"""
    
    
    def plan_strategy(self, analysis: ProblemDescription) -> StrategyOutput:
        """Plan a strategy based on the problem analysis"""
        
        prompt = STRATEGY_PLANNING_PROMPT.format(
            analysis=analysis  # Better formatting
        )
        messages = [
        SystemMessage(content="You are a JSON API. Return ONLY valid JSON, no markdown."),
        HumanMessage(content=prompt)
        ]
        
        # self.llm already configured with structured output
        result = self.llm.invoke(messages)
        
        return result