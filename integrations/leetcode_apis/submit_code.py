import os

from .client import LeetCodeAPI


def submit_code_on_leetcode(problem_slug, code_lang, code):
    api = LeetCodeAPI(os.getenv("LEETCODE_SESSION"), os.getenv("LEETCODE_CSRFTOKEN"))
    return api.submit_code(problem_slug, code_lang, code)
