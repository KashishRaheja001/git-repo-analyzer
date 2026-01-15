import streamlit as st
from agents.repo_explainer import app   # your LangGraph app

st.set_page_config(page_title="GitHub Repo Explainer Agent", layout="wide")

st.title("🧠 GitHub Repository Explainer")
st.write("Paste a GitHub repo URL and let the agent explain it.")

# ---- User Inputs ----
repo_url = st.text_input(
    "GitHub Repository URL",
    placeholder="https://github.com/pallets/flask"
)

explanation_level = st.selectbox(
    "Explanation Level",
    ["beginner", "intermediate", "advanced"]
)

run_button = st.button("Analyze Repository")

# ---- Run Agent ----
if run_button:
    if not repo_url:
        st.error("Please enter a GitHub repository URL.")
    else:
        with st.spinner("Analyzing repository..."):
            initial_state = {
                "input": {
                    "repo_url": repo_url,
                    "branch": "main",
                    "user_goal": "understand repo",
                    "explanation_level": explanation_level
                }
            }

            try:
                final_state = app.invoke(initial_state)
                output = final_state["output"]["structured_text"]

                st.success("Analysis complete!")

                st.markdown("## 📘 Repository Explanation")
                st.markdown(output)

            except Exception as e:
                st.error("Something went wrong while running the agent.")
                st.exception(e)
