"""
Prompt templates for problem analysis tasks.

This module contains the prompt templates used by the ProblemAnalystAgent
to extract structured information from LeetCode problem descriptions.
"""

PROBLEM_ANALYSIS_PROMPT = """
You are an expert competitive programmer analyzing a LeetCode problem.

Problem Description:
{description}

Analyze this problem and extract:
1. Input format and data types
2. Output format
3. Constraints (time/space complexity limits)
4. Example cases with explanations
5. Core problem requirements
6. Difficulty level
7. Related algorithmic topics

You MUST respond with ONLY a valid JSON object in this exact format:
{{
    "input_format": "description of input",
    "output_format": "description of output",
    "constraints": ["constraint1", "constraint2"],
    "examples": ["example1 with explanation", "example2 with explanation"],
    "description": "core problem description",
    "difficulty": "Easy/Medium/Hard",
    "topics": ["topic1", "topic2"],
}}

Do NOT include any text before or after the JSON. Do NOT use markdown code blocks.
Return ONLY the JSON object.
"""
