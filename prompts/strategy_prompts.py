"""
Prompt templates for strategy planning tasks.

This module contains the prompt templates used by the StrategyPlannerAgent
to select optimal algorithmic approaches based on problem characteristics.
"""

STRATEGY_PLANNING_PROMPT = """Analyze the following LeetCode problem and determine the best algorithmic strategy.

Problem Analysis:
{analysis}

You MUST respond with ONLY a valid JSON object matching this structure:
{{
    "strategy": "primary_strategy_name",
    "reasoning": "detailed explanation of why this strategy is optimal for this problem",
    "time_complexity": "O(n) notation with explanation",
    "space_complexity": "O(1) notation with explanation",
    "alternative_approaches": ["approach1", "approach2", "approach3"]
}}

Available Strategies:
- two_pointers: For problems with sorted arrays or sequences requiring comparison from both ends
- sliding_window: For contiguous subarrays/substrings with variable/fixed window size
- dynamic_programming: For optimization problems with overlapping subproblems
- greedy: For local optimal choices leading to global optimum
- backtracking: For exploring all possible solutions (permutations, combinations)
- graph_traversal: For BFS/DFS on graphs or trees
- binary_search: For sorted arrays or search space reduction
- hash_table: For fast lookups and frequency counting
- divide_and_conquer: For breaking problems into smaller subproblems
- monotonic_stack: For next greater/smaller element problems
- heap: For k-th largest/smallest or priority-based problems
- trie: For prefix-based string operations

Instructions:
1. Choose ONE primary strategy from the list above
2. Explain WHY this strategy fits the problem constraints and requirements
3. Provide Big-O notation for time and space complexity
4. List 2-3 alternative approaches that could work but are less optimal

Return ONLY the JSON object. No markdown, no code blocks, no additional text.
"""
