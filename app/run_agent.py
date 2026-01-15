from agents.repo_explainer import app   # your compiled LangGraph app

if __name__ == "__main__":
    initial_state = {
        "input": {
            "repo_url": "https://github.com/pallets/flask",
            "branch": "main",
            "user_goal": "understand repo",
            "explanation_level": "beginner"
        }
    }

    final_state = app.invoke(initial_state)

    print("\n===== FINAL OUTPUT =====\n")
    print(final_state["output"]["structured_text"])
