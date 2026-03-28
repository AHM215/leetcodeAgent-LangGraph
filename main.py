# examples/simple_solve.py
from graphs.main_graph import create_leetcode_graph
from integrations.leetcode_apis.client import LeetCodeAPI
from config.settings import settings

def solve_problem(problem_url: str):
    """Solve a LeetCode problem"""
    
    # Initialize
    client = LeetCodeAPI(settings.leetcode_session, settings.csrftoken)
    graph = create_leetcode_graph()
    
    # Fetch problem
    problem_data = client.fetch_problem_plain_text(problem_url)
    # print(f"Fetched problem: {problem_data}")
    template = client.generate_template(problem_data[1], settings.default_language)
    
    # Initial state
    initial_state = {
        "description": problem_data[0],
        "problem_slug": problem_data[1],
        "template": template,
        "code_lang": settings.default_language,
    }
    

    # Run graph
    final_state = graph.invoke(
        initial_state,
        config={"configurable": {"thread_id": problem_data[1]}}
    )
    print(f"Final state: {final_state}")
    
    # Display results
    print(f"Status: {final_state['status']}")
    print(f"Attempts: {final_state['attempt_count']}")
    
    if final_state.get("submission_result"):
        result = final_state["submission_result"]
        print(f"Accepted: {result.get('status_msg') == 'Accepted'}")
    
    return final_state

if __name__ == "__main__":
    solve_problem("https://leetcode.com/problems/two-sum/")