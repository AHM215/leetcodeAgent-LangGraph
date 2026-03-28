from .client import LeetCodeAPI
import os

def run_code_on_leetcode(problem_slug, code_lang, code):
    api = LeetCodeAPI(os.getenv("LEETCODE_SESSION"), os.getenv("csrftoken"))
    return api.run_code(problem_slug, code_lang, code)