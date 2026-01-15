from typing import Dict
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)

def flow_analyzer_node(state: Dict) -> Dict:
    """
    Reads:
      - state["repo_context"]["entry_points"]
      - state["analysis"]["component_structure"]
      - state["repo_context"]["file_tree"]

    Writes:
      - state["analysis"]["control_flow"]
      - state["analysis"]["data_flow"]
    """

    entry_points = state["repo_context"].get("entry_points", [])
    file_tree = state["repo_context"].get("file_tree", {})
    component_structure = state["analysis"].get("component_structure", "")

    system_prompt = """
    You are a senior software engineer analyzing execution flow.

    Rules:
    - Base reasoning only on repository structure and entry points.
    - Do NOT speculate about unseen runtime behavior.
    - Do NOT explain for beginners.
    - Be precise and sequential.
    """

    human_prompt = f"""
    Repository entry points:
    {entry_points}

    Component structure:
    {component_structure}

    File tree:
    {file_tree}

    Task:
    1. Describe the CONTROL FLOW (execution order) starting from entry points.
    2. Describe the DATA FLOW (how data moves between components).

    Output format:

    Control Flow:
    <step-by-step execution>

    Data Flow:
    <component-to-component data movement>
    """

    response = llm.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=human_prompt)
    ])

    content = response.content.strip()

    control_flow = ""
    data_flow = ""

    if "Control Flow:" in content:
        control_flow = content.split("Control Flow:")[1].split("Data Flow:")[0].strip()

    if "Data Flow:" in content:
        data_flow = content.split("Data Flow:")[1].strip()

    state.setdefault("analysis", {})

    state["analysis"].update({
        "control_flow": control_flow,
        "data_flow": data_flow
    })

    return state
