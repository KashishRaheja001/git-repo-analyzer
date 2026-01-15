from typing import Dict
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.3
)

def structural_explainer_node(state: Dict) -> Dict:
    """
    Reads:
      - state["analysis"]["component_structure"]
      - state["input"]["explanation_level"]

    Writes:
      - state["explanation"]["folder_explanations"]
    """

    component_structure = state["analysis"].get("component_structure", "")
    explanation_level = state["input"].get("explanation_level", "intermediate")

    system_prompt = """
    You are a technical documentation expert.

    Rules:
    - Explain responsibilities of folders/modules only.
    - Do NOT introduce new system behavior.
    - Do NOT explain control or data flow.
    - Stay grounded in provided structure.
    """

    human_prompt = f"""
    Component / Module Structure:
    {component_structure}

    Explanation Level:
    {explanation_level}

    Task:
    For each major folder or module:
    - Explain its responsibility
    - Explain how it fits into the system

    Guidelines:
    - Beginner: simple, short, conceptual
    - Intermediate: clear responsibilities and interactions
    - Advanced: precise, technical, concise

    Output format:
    Folder / Module Name:
    Explanation
    """

    response = llm.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=human_prompt)
    ])

    folder_explanations = response.content.strip()

    state.setdefault("explanation", {})
    state["explanation"].update({
        "folder_explanations": folder_explanations
    })

    return state
