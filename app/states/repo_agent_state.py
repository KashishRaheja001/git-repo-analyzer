from pydantic import BaseModel
from typing import List, Dict, Optional


# ---------- USER INPUT (IMMUTABLE) ----------
class InputState(BaseModel):
    repo_url: str
    branch: Optional[str] = "main"
    user_goal: Optional[str]
    explanation_level: str  # beginner | intermediate | advanced


# ---------- FACTUAL REPO CONTEXT ----------
class RepoContextState(BaseModel):
    file_tree: Dict
    author: Optional[str]
    languages: List[str]
    frameworks: List[str]
    libraries: List[str]
    config_files: List[str]
    docker_files: List[str]
    entry_points: List[str]
    overview: Optional[str]


# ---------- INTELLIGENCE / REASONING ----------
class RepoAnalysisState(BaseModel):
    architecture_style: str
    module_map: Dict
    dependency_graph: Dict
    data_flow: str
    control_flow: str
    component_structure: Dict
    key_design_patterns: List[str]
    overview: str


# ---------- HUMAN-FRIENDLY EXPLANATION ----------
class ExplanationState(BaseModel):
    high_level_overview: str
    folder_explanations: Dict
    function_relationships: str
    execution_flow_story: str
    mental_model: Optional[str]


# ---------- FINAL OUTPUT / RENDERABLE ----------
class OutputState(BaseModel):
    structured_text: str
    diagram_description: str
    flow_chart: Dict
    video_script: Optional[str]


# ---------- GRAPH CONTROL ----------
class ControlState(BaseModel):
    current_node: str
    completed_nodes: List[str]
    errors: List[str]
    next_node: Optional[str]
    retry_count: int = 0


# ---------- GLOBAL AGENT STATE ----------
class GlobalAgentState(BaseModel):
    input: InputState
    repo_context: RepoContextState
    analysis: RepoAnalysisState
    explanation: ExplanationState
    output: OutputState
    control: ControlState
