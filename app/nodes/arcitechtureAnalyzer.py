from typing import Dict
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)

def architecture_analyzer_node(state: Dict) -> Dict:
    """
    Reads:
      - state["repo_context"]

    Writes:
      - state["analysis"]["architecture_style"]
      - state["analysis"]["component_structure"]
      - state["analysis"]["overview"]
    """

    repo_context = state["repo_context"]

    system_prompt = """
    You are a senior software architect performing static repository analysis.

    Rules:
    - Base conclusions ONLY on provided repository facts.
    - Do NOT speculate beyond evidence.
    - Do NOT explain for beginners.
    - Be concise and technical.
    """

    human_prompt = f"""
    Repository facts:

    Languages:
    {repo_context["languages"]}

    Entry points:
    {repo_context["entry_points"]}

    File tree:
    {repo_context["file_tree"]}

    Config files:
    {repo_context["config_files"]}

    Docker files:
    {repo_context["docker_files"]}

    Task:
    1. Identify the overall architecture style (one short phrase).
    2. Identify major components/modules and their responsibilities.
    3. Provide a 2–3 line technical overview.

    Output format:
    Architecture Style:
    <text>

    Component Structure:
    <bullet-style text>

    Overview:
    <short paragraph>
    """

    response = llm.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=human_prompt)
    ])

    content = response.content.strip()

    # Very light parsing (intentionally simple for v1)
    architecture_style = ""
    component_structure = ""
    overview = ""

    if "Architecture Style:" in content:
        architecture_style = content.split("Architecture Style:")[1].split("Component Structure:")[0].strip()

    if "Component Structure:" in content:
        component_structure = content.split("Component Structure:")[1].split("Overview:")[0].strip()

    if "Overview:" in content:
        overview = content.split("Overview:")[1].strip()

    # Initialize analysis state if missing
    state.setdefault("analysis", {})

    state["analysis"].update({
        "architecture_style": architecture_style,
        "component_structure": component_structure,
        "overview": overview
    })

    return state
