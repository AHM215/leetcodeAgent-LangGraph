import json
import re
import time
from typing import Any

import requests
from bs4 import BeautifulSoup
from tenacity import retry, retry_if_exception_type, stop_after_attempt, wait_exponential

from config.logging import get_logger
from config.settings import settings

logger = get_logger(__name__)


class LeetCodeAPI:
    """
    LeetCode API client for fetching problems, running code, and submitting solutions.

    Uses the application settings for authentication credentials and includes
    retry logic for resilient API interactions.
    """

    def __init__(self, leetcode_session: str | None = None, csrftoken: str | None = None):
        """
        Initialize LeetCode API client.

        Args:
            leetcode_session: Optional session token (uses settings if not provided)
            csrftoken: Optional CSRF token (uses settings if not provided)
        """
        self.leetcode_session = leetcode_session or settings.leetcode_session
        self.csrftoken = csrftoken or settings.csrftoken
        self.base_url = "https://leetcode.com"
        self.graphql_url = f"{self.base_url}/graphql/"

    def _get_headers(self) -> dict[str, str]:
        headers = {
            "Content-Type": "application/json",
            "Cookie": f"LEETCODE_SESSION={self.leetcode_session}; csrftoken={self.csrftoken}",
        }
        logger.debug("Generated headers for request")
        return headers

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10),
        retry=retry_if_exception_type((requests.RequestException, json.JSONDecodeError)),
    )
    def fetch_problem_plain_text(self, link: str) -> tuple[str, str]:
        match = re.search(r"/problems/([^/]+)/", link)
        if not match:
            raise ValueError("Invalid LeetCode problem URL")
        slug = match.group(1)
        logger.info(f"Extracting problem slug: {slug}")

        payload = json.dumps(
            {
                "query": """query questionContent($titleSlug: String!) {
      question(titleSlug: $titleSlug) {
        content
        mysqlSchemas
      }
    }""",
                "variables": {"titleSlug": slug},
            }
        )
        logger.debug("Prepared GraphQL payload for problem content")

        try:
            logger.info(f"Fetching problem content for: {slug}")
            response = requests.post(self.graphql_url, headers=self._get_headers(), data=payload)
            logger.debug(f"Response status: {response.status_code}")
            response.raise_for_status()

            response_json = response.json()
            html_content = response_json.get("data", {}).get("question", {}).get("content", "")
            if not html_content:
                logger.warning("No content found for problem")
                return "", slug

            soup = BeautifulSoup(html_content, "html.parser")
            logger.info("Successfully fetched and parsed problem text")
            return soup.get_text(), slug
        except requests.exceptions.RequestException as e:
            logger.error(f"Network error fetching problem: {e}")
            raise
        except json.JSONDecodeError as e:
            logger.error(f"JSON decode error: {e}")
            raise

    def generate_template(self, problem_slug, code_lang):
        payload = json.dumps(
            {
                "query": """
                query questionEditorData($titleSlug: String!) {
                  question(titleSlug: $titleSlug) {
                    questionId
                    questionFrontendId
                    codeSnippets {
                      lang
                      langSlug
                      code
                    }
                    envInfo
                    enableRunCode
                  }
                }
            """,
                "variables": {"titleSlug": problem_slug},
            }
        )
        logger.debug("Prepared GraphQL payload for code template")

        try:
            logger.info(f"Generating template for {problem_slug} in {code_lang}")
            response = requests.post(self.graphql_url, headers=self._get_headers(), data=payload)
            logger.debug(f"Response status: {response.status_code}")
            response.raise_for_status()
            data = response.json()

            code_snippets = data["data"]["question"]["codeSnippets"]
            available_langs = [s["langSlug"] for s in code_snippets]
            logger.debug(f"Available languages: {available_langs}")

            matched_snippet = next((s for s in code_snippets if s["langSlug"] == code_lang), None)
            if matched_snippet:
                logger.info("Successfully generated code template")
                return matched_snippet["code"]
            else:
                logger.warning(f"No template found for language: {code_lang}")
                return f"No code found for language: {code_lang}"
        except (requests.exceptions.RequestException, KeyError) as e:
            logger.error(f"Error generating template: {e}")
            return f"Error fetching code: {e}"

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10),
        retry=retry_if_exception_type((requests.RequestException, json.JSONDecodeError)),
    )
    def run_code(self, problem_slug: str, code_lang: str, code: str) -> dict[str, Any]:
        try:
            logger.info(f"Running code for problem: {problem_slug}")
            question_id = self._get_question_id(problem_slug)
            url = f"{self.base_url}/problems/{problem_slug}/interpret_solution/"

            test_cases = self._get_example_test_cases(problem_slug)
            logger.debug(f"Using test cases: {len(test_cases)} cases")

            payload = json.dumps(
                {
                    "lang": code_lang,
                    "question_id": question_id,
                    "typed_code": code,
                    "data_input": "\n".join(test_cases),
                }
            )
            logger.debug("Prepared code execution payload")

            headers = self._get_headers()
            headers["x-csrftoken"] = self.csrftoken
            headers["Origin"] = self.base_url
            headers["Referer"] = f"{self.base_url}/problems/{problem_slug}"

            response = requests.post(url, headers=headers, json=payload)
            logger.debug(f"Code execution response status: {response.status_code}")
            response.raise_for_status()
            interpret_id = response.json().get("interpret_id")
            logger.info(f"Code execution started - ID: {interpret_id}")

            logger.info("Waiting for execution results...")
            time.sleep(4)

            check_url = f"{self.base_url}/submissions/detail/{interpret_id}/check/"
            response = requests.get(check_url, headers=headers)
            logger.debug(f"Result check status: {response.status_code}")
            response.raise_for_status()
            logger.info("Code execution completed successfully")
            return response.json()
        except (requests.exceptions.RequestException, KeyError) as e:
            logger.error(f"Error running code: {e}")
            raise

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10),
        retry=retry_if_exception_type((requests.RequestException, json.JSONDecodeError)),
    )
    def submit_code(self, problem_slug: str, code_lang: str, code: str) -> dict[str, Any]:
        try:
            logger.info(f"Submitting code for problem: {problem_slug}")
            question_id = self._get_question_id(problem_slug)
            url = f"{self.base_url}/problems/{problem_slug}/submit/"

            payload = json.dumps(
                {"lang": code_lang, "question_id": question_id, "typed_code": code}
            )
            logger.debug("Prepared submission payload")

            headers = self._get_headers()
            headers["x-csrftoken"] = self.csrftoken
            headers["Origin"] = self.base_url
            headers["Referer"] = f"{self.base_url}/problems/{problem_slug}"

            response = requests.post(url, headers=headers, data=payload)
            logger.debug(f"Submission response status: {response.status_code}")
            response.raise_for_status()
            submission_id = response.json().get("submission_id")
            logger.info(f"Code submitted - ID: {submission_id}")

            logger.info("Waiting for submission results...")
            time.sleep(4)

            check_url = f"{self.base_url}/submissions/detail/{submission_id}/check/"
            response = requests.get(check_url, headers=headers)
            logger.debug(f"Submission check status: {response.status_code}")
            response.raise_for_status()
            logger.info("Code submission completed successfully")
            return response.json()
        except (requests.exceptions.RequestException, KeyError) as e:
            logger.error(f"Error submitting code: {e}")
            raise

    def _get_question_id(self, problem_slug: str) -> str:
        try:
            logger.debug(f"Fetching question ID for {problem_slug}")
            payload = json.dumps(
                {
                    "query": """
                    query consolePanelConfig($titleSlug: String!) {
                      question(titleSlug: $titleSlug) {
                        questionId
                      }
                    }
                """,
                    "variables": {"titleSlug": problem_slug},
                }
            )
            response = requests.post(self.graphql_url, headers=self._get_headers(), data=payload)
            logger.debug(f"Question ID response status: {response.status_code}")
            response.raise_for_status()
            question_id = response.json()["data"]["question"]["questionId"]
            logger.debug(f"Fetched question ID: {question_id}")
            return question_id
        except (requests.exceptions.RequestException, KeyError) as e:
            logger.error(f"Error fetching question ID: {e}")
            raise

    def _get_example_test_cases(self, problem_slug: str) -> list[str]:
        try:
            logger.debug(f"Fetching example test cases for {problem_slug}")
            payload = json.dumps(
                {
                    "query": """
                    query consolePanelConfig($titleSlug: String!) {
                      question(titleSlug: $titleSlug) {
                        exampleTestcaseList
                      }
                    }
                """,
                    "variables": {"titleSlug": problem_slug},
                }
            )
            response = requests.post(self.graphql_url, headers=self._get_headers(), data=payload)
            logger.debug(f"Test cases response status: {response.status_code}")
            response.raise_for_status()
            test_cases = response.json()["data"]["question"]["exampleTestcaseList"]
            logger.debug(f"Fetched {len(test_cases)} test cases")
            return test_cases
        except (requests.exceptions.RequestException, KeyError) as e:
            logger.error(f"Error fetching example test cases: {e}")
            raise
