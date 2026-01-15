from typing import Dict

def output_formatter_node(state: Dict) -> Dict:
    """
    Reads:
      - state["explanation"]

    Writes:
      - state["output"]
    """

    explanation = state.get("explanation", {})

    high_level = explanation.get("high_level_overview", "")
    mental_model = explanation.get("mental_model", "")
    folder_explanations = explanation.get("folder_explanations", "")
    execution_story = explanation.get("execution_flow_story", "")
    function_relationships = explanation.get("function_relationships", "")

    # ---- Structured Text Output ----
    structured_text = f"""
# Repository Overview

{high_level}

"""

    if mental_model:
        structured_text += f"""
## Mental Model

{mental_model}
"""

    structured_text += f"""
## Folder / Module Responsibilities

{folder_explanations}

## Execution Flow

{execution_story}
"""

    if function_relationships:
        structured_text += f"""
## Function & Component Interactions

{function_relationships}
"""

    structured_text = structured_text.strip()

    # ---- Diagram Description (for visual tools) ----
    diagram_description = f"""
System Components Diagram:
- Components derived from folder structure
- Arrows indicate data and control flow
- Entry points initiate execution
- Flow progresses through core modules

Execution Order:
{execution_story}
""".strip()

    # ---- Flow Chart (step summary) ----
    flow_chart = f"""
Start
↓
Entry Point
↓
Core Components
↓
Business Logic
↓
Output / Response
""".strip()

    state["output"] = {
        "structured_text": structured_text,
        "diagram_description": diagram_description,
        "flow_chart": flow_chart,
        "video_script": ""  # optional, filled by VideoScriptNode later
    }

    return state
