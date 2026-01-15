from typing import Dict
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.4  # slight flexibility for human-friendly phrasing
)

def high_level_explainer_node(state: Dict) -> Dict:
    """
    Reads:
      - state["analysis"]
      - state["input"]["explanation_level"]

    Writes:
      - state["explanation"]["high_level_overview"]
      - state["explanation"]["mental_model"]
    """

    analysis = state.get("analysis", {})
    explanation_level = state["input"].get("explanation_level", "intermediate")

    system_prompt = """
    You are an expert technical communicator.

    Your task is to explain a software repository clearly and accurately.
    You must NOT introduce new technical facts.
    You must NOT speculate.
    Adjust depth based on explanation level.
    """

    human_prompt = f"""
    Architecture Style:
    {analysis.get("architecture_style")}

    Component Structure:
    {analysis.get("component_structure")}

    Control Flow:
    {analysis.get("control_flow")}

    Data Flow:
    {analysis.get("data_flow")}

    Explanation Level:
    {explanation_level}

    Tasks:
    1. Write a concise high-level overview of how this repository works.
    2. Provide an intuitive mental model to help someone understand the system.

    Guidelines:
    - Beginner: simple, non-jargony, conceptual
    - Intermediate: some structure and flow
    - Advanced: precise and technical
    """

    response = llm.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=human_prompt)
    ])

    content = response.content.strip()

    overview = content
    mental_model = ""

    # Optional: split if mental model is explicitly marked
    if "Mental Model:" in content:
        overview = content.split("Mental Model:")[0].strip()
        mental_model = content.split("Mental Model:")[1].strip()

    state.setdefault("explanation", {})

    state["explanation"].update({
        "high_level_overview": overview,
        "mental_model": mental_model
    })

    return state
