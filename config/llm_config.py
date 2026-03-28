"""
LLM model configuration management for the LeetCode Agent.

This module handles loading and parsing of LLM model configurations from YAML files.
It supports multiple model providers and resolves environment variables in configuration.
"""

import os
from typing import Any

import yaml

from config.logging import get_logger

logger = get_logger(__name__)


def get_llm_config(model_name: str, yaml_path: str = "config/llm.yaml") -> dict[str, Any]:
    with open(yaml_path) as f:
        config = yaml.safe_load(f)

    for model in config.get("model_list", []):
        if model["model_name"] == model_name:
            params = model.get("litellm_params", {})

            # Resolve env variables like: os.environ/KEY
            for k, v in params.items():
                if isinstance(v, str) and v.startswith("os.environ/"):
                    env_key = v.split("/")[-1]
                    params[k] = os.getenv(env_key)

            return params

    raise ValueError(f"Model '{model_name}' not found")
