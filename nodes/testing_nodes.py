from integrations.leetcode_apis.client import LeetCodeAPI
from integrations.leetcode_apis import submit_code
from state.schemas import LeetCodeState
from config.settings import Settings


def run_tests(state: LeetCodeState) -> LeetCodeState:
    """
    Node that executes code in the LeetCode environment.
    Updates the state with test results and attempt count.
    """
    client = LeetCodeAPI(Settings().leetcode_session, Settings().csrftoken)
    output = client.run_code(
        state["problem_slug"],
        state["code_lang"],
        state["generated_code"]
    )

    return {**state,
            "test_results": output,
            "attempt_count": state["attempt_count"],
            "status": "tested"
    }

def submit_solution(state: LeetCodeState) -> LeetCodeState:
    """
    Node that submits code to LeetCode.
    Updates the state with submission results and final status.
    """
    client = LeetCodeAPI()
    result = client.submit_code(
        state["problem_slug"],
        state["code_lang"],
        state["generated_code"].content
    )

    # Update full state
    state["submission_result"] = result
    if result.get("success"):
        state["status"] = "submitted"
    else:
        state["status"] = "failed"

    return {**state,
            "submission_result": result,
            "status": state["status"]
    }

def handle_failure(state: LeetCodeState) -> LeetCodeState:
    """
    Node that handles failure after max attempts.
    Updates the state with failure status and error information.
    """
    state["status"] = "failed"
    state["errors"].append("Max attempts reached without passing tests.")
    
    return {**state, "errors": state["errors"], "status": "failed"}