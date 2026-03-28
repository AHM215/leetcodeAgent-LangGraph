"""
Prompt templates for code generation tasks.

This module contains the prompt templates used by the CodeWriterAgent
to generate executable code solutions based on problem analysis and strategy.
"""

CODING_PROMPT = """
Implement a complete, correct solution using the selected strategy:
**Implementation Requirements:**
1. Use the provided LeetCode template structure: {leetcode_template}
2. Follow the algorithmic approach from strategy: {strategy}
3. Address all requirements from analysis: {analysis}
4. Write clean, efficient {code_lang} code
5. Handle all edge cases and constraints
6. Include proper variable names and code structure

**Error Handling (if applicable):**
{error_feedback}

**Code Quality Standards:**
- Use clear, descriptive variable names
- Add comments for complex logic
- Ensure optimal time/space complexity
- Handle all edge cases mentioned in constraints
- Follow {code_lang} best practices

**Output Format:**
Return ONLY the implementation code without:
- Markdown formatting (no ```{code_lang}``` blocks)
- Additional explanations or comments outside the code
- Function signatures beyond what's in the template

The code should be ready to copy-paste into LeetCode and run successfully.
"""
