"""
Base agent class for LLM interactions in the LeetCode solving workflow.

This module provides the foundational agent class that all specialized agents inherit from.
It handles LLM initialization, configuration, and provides a consistent interface for
agent interactions throughout the system.
"""

from typing import Any

from langchain_core.exceptions import OutputParserException
from langchain_ollama import ChatOllama

from config.llm_config import get_llm_config
from config.logging import get_logger

logger = get_logger(__name__)


class BaseAgent:
    """
    Base class for all LLM agents in the LeetCode solving system.

    This class provides common functionality for LLM interactions including:
    - Model initialization and configuration
    - Consistent prompt handling
    - Error handling and debugging support
    - Structured output parsing (when needed)

    All specialized agents (ProblemAnalystAgent, StrategyPlannerAgent, etc.)
    should inherit from this class to ensure consistent behavior.
    """

    def __init__(
        self, model_name: str = "qwen3", debug: bool = False, use_structured_output: bool = False
    ) -> None:
        """
        Initialize the base agent with LLM configuration.

        Args:
            model_name: Name of the LLM model to use (default: "qwen3")
            debug: Enable debug output for troubleshooting (default: False)
            use_structured_output: Whether to use structured output parsing (default: False)
        """
        self.debug = debug
        self.use_structured_output = use_structured_output

        # Get model configuration
        try:
            config = get_llm_config(model_name)
        except (FileNotFoundError, ValueError) as e:
            logger.warning(f"Could not load config for {model_name}, using defaults: {e}")
            config = {}

        # Initialize the LLM
        self.model = ChatOllama(
            model="qwen3:4b",
            api_base=config.get("api_base"),
            temperature=0.1,
        )

        # Alias for backwards compatibility
        self.llm = self.model

        logger.debug(f"Initialized {self.__class__.__name__} with model: {model_name}")

    def invoke(self, prompt: str) -> str | Any:
        """
        Invoke the LLM with a prompt and return the response.

        Args:
            prompt: The input prompt to send to the LLM

        Returns:
            The LLM response (string content or structured object)

        Raises:
            OutputParserException: If structured output parsing fails
        """
        logger.debug(f"Invoking LLM with prompt length: {len(prompt)}")

        if self.use_structured_output:
            try:
                response = self.llm.invoke(prompt)
                logger.debug("LLM response received successfully")
                return response
            except OutputParserException as e:
                if self.debug:
                    logger.error("=" * 80)
                    logger.error("🔍 DEBUG: OUTPUT PARSING FAILED")
                    logger.error("=" * 80)
                    logger.error("📝 RAW LLM OUTPUT:")
                    logger.error("-" * 80)
                    logger.error(e.llm_output)
                    logger.error("-" * 80)
                    logger.error(f"❌ ERROR: {str(e)}")
                    logger.error("=" * 80)
                raise
        else:
            response = self.llm.invoke(prompt)
            content = response.content if hasattr(response, "content") else response
            logger.debug(f"LLM response content length: {len(str(content))}")
            return content
