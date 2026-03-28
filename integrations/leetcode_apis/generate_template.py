from .client import LeetCodeAPI
import os

def generate_leetcode_template(problem_slug, code_lang):
    api = LeetCodeAPI(os.getenv("LEETCODE_SESSION"), os.getenv("csrftoken"))
    return api.generate_template(problem_slug, code_lang)