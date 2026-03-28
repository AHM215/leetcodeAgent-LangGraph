import os

from .client import LeetCodeAPI


def generate_leetcode_template(problem_slug, code_lang):
    api = LeetCodeAPI(os.getenv("LEETCODE_SESSION"), os.getenv("LEETCODE_CSRFTOKEN"))
    return api.generate_template(problem_slug, code_lang)
