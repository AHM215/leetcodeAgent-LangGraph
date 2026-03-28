# test.py
from config.settings import Settings
from integrations.leetcode_apis.client import (
    LeetCodeAPI,  # make sure client.py and test.py are in same folder
)

# Load session info from environment variables

LEETCODE_SESSION = Settings().leetcode_session
CSRFTOKEN = Settings().csrftoken

if not LEETCODE_SESSION or not CSRFTOKEN:
    raise ValueError("Please set LEETCODE_SESSION and csrftoken environment variables!")

# Initialize API client
api = LeetCodeAPI(leetcode_session=LEETCODE_SESSION, csrftoken=CSRFTOKEN)

# Example problem
problem_url = "https://leetcode.com/problems/two-sum/"

# 1️⃣ Fetch plain text problem
try:
    text, slug = api.fetch_problem_plain_text(problem_url)
    print(f"\nProblem text for '{slug}':\n{text[:500]}...")  # print first 500 chars
except Exception as e:
    print(f"Error fetching problem text: {e}")

# 2️⃣ Generate template code for Python3
try:
    template = api.generate_template(slug, "cpp")
    print(f"\nGenerated template for '{slug}' (cpp):\n{template}")
except Exception as e:
    print(f"Error generating template: {e}")

# 3️⃣ Run code (example using a trivial solution)
try:
    code = """
#include <unordered_map>\n#include <vector>\n\nclass Solution {\npublic:\n    vector<int> twoSum(vector<int>& nums, int target) {\n        unordered_map<int, int> numIndexMap;\n        for (int i = 0; i < nums.size(); i++) {\n            int complement = target - nums[i];\n            if (numIndexMap.find(complement) != numIndexMap.end()) {\n                return {numIndexMap[complement], i};\n            }\n            numIndexMap[nums[i]] = i;\n        }\n        return {-1, -1};\n    }\n};
"""
    run_result = api.run_code(slug, "cpp", code)
    print(f"\nRun result:\n{run_result}")
except Exception as e:
    print(f"Error running code: {e}")

# 4️⃣ Submit code
try:
    submit_result = api.submit_code(slug, "cpp", code)
    print(f"\nSubmit result:\n{submit_result}")
except Exception as e:
    print(f"Error submitting code: {e}")
