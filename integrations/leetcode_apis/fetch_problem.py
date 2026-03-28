from .client import LeetCodeAPI
import os

def fetch_leetcode_problem_plain_text(link):
    api = LeetCodeAPI(os.getenv("LEETCODE_SESSION"), os.getenv("csrftoken"))
    return api.fetch_problem_plain_text(link)