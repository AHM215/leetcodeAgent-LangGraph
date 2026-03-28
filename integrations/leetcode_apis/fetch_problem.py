import os

from .client import LeetCodeAPI


def fetch_leetcode_problem_plain_text(link):
    api = LeetCodeAPI(os.getenv("LEETCODE_SESSION"), os.getenv("LEETCODE_CSRFTOKEN"))
    return api.fetch_problem_plain_text(link)
