from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage
from langchain_core.exceptions import OutputParserException
import logging
from config.llm_config import get_llm_config
import json
import re


class BaseAgent:
    """Base class for all LLM agents using LiteLLM (LangChain wrapper)"""
    
    def __init__(self, model_name: str = "qwen3"):
        config = get_llm_config(model_name)

        self.model = ChatOllama(
            model="qwen3:4b",
            api_base=config.get("api_base"),
            temperature=0.1,
        )
        
        
        self.llm = self.model
    
    def invoke(self, prompt: str):
        """Invoke the LLM with a prompt"""
        if self.pydantic_object:            
            try:
                response = self.llm.invoke(prompt)
                logging.debug(f"LLM raw response: {response}")
                return response
            except OutputParserException as e:
                if self.debug:
                    print("\n" + "=" * 80)
                    print("🔍 DEBUG: OUTPUT PARSING FAILED")
                    print("=" * 80)
                    print("📝 RAW LLM OUTPUT:")
                    print("-" * 80)
                    print(e.llm_output)
                    print("-" * 80)
                    print("❌ ERROR:", str(e))
                    print("=" * 80 + "\n")
                raise
        else:
            response = self.llm.invoke(prompt)
            return response.content if hasattr(response, 'content') else response