from typing import Dict
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.3
)

def execution_story_node(state: Dict) -> Dict:
    """
    Reads:
      - state["analysis"]["control_flow"]
      - state["analysis"]["data_flow"]
      - state["input"]["explanation_level"]

    Writes:
      - state["explanation"]["execution_flow_story"]
      - state["explanation"]["function_relationships"]
    """

    control_flow = state["analysis"].get("control_flow", "")
    data_flow = state["analysis"].get("data_flow", "")
    explanation_level = state["input"].get("explanation_level", "intermediate")

    system_prompt = """
    You are a senior engineer describing runtime behavior of a system.

    Rules:
    - Do NOT introduce new facts.
    - Do NOT speculate beyond provided flow.
    - Focus on execution order and interactions.
    - Be clear and sequential.
    """

    human_prompt = f"""
    Control Flow:
    {control_flow}

    Data Flow:
    {data_flow}

    Explanation Level:
    {explanation_level}

    Tasks:
    1. Write a step-by-step execution story describing what happens when the system runs.
    2. Describe key function/component interactions involved during execution.

    Guidelines:
    - Beginner: simple steps, minimal jargon
    - Intermediate: clear sequencing and interactions
    - Advanced: precise, technical flow
    """

    response = llm.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=human_prompt)
    ])

    content = response.content.strip()

    execution_flow_story = content
    function_relationships = ""

    # Optional split if model labels sections
    if "Function Relationships:" in content:
        execution_flow_story = content.split("Function Relationships:")[0].strip()
        function_relationships = content.split("Function Relationships:")[1].strip()

    state.setdefault("explanation", {})
    state["explanation"].update({
        "execution_flow_story": execution_flow_story,
        "function_relationships": function_relationships
    })

    return state
