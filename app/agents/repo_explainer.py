from langgraph.graph import StateGraph, END
from typing import Dict
from dotenv import load_dotenv
import os

load_dotenv()

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")


from nodes.repoFetcher import repo_fetcher_node
from nodes.repoParser import repo_parser_node
from nodes.arcitechtureAnalyzer import architecture_analyzer_node
from nodes.structureExplainer import structural_explainer_node
from nodes.flowAnalyzer import flow_analyzer_node
from nodes.executionExplainer import execution_story_node
from nodes.output import output_formatter_node 
from nodes.explainer import high_level_explainer_node 

graph = StateGraph(Dict)


graph.add_node("repo_fetcher", repo_fetcher_node)
graph.add_node("repo_parser", repo_parser_node)
graph.add_node("architecture_analyzer", architecture_analyzer_node)
graph.add_node("flow_analyzer", flow_analyzer_node)
graph.add_node("high_level_explainer", high_level_explainer_node)
graph.add_node("structural_explainer", structural_explainer_node)
graph.add_node("execution_story", execution_story_node)
graph.add_node("output_formatter", output_formatter_node)


graph.set_entry_point("repo_fetcher")


graph.add_edge("repo_fetcher", "repo_parser")
graph.add_edge("repo_parser", "architecture_analyzer")
graph.add_edge("architecture_analyzer", "flow_analyzer")
graph.add_edge("flow_analyzer", "high_level_explainer")
graph.add_edge("high_level_explainer", "structural_explainer")
graph.add_edge("structural_explainer", "execution_story")
graph.add_edge("execution_story", "output_formatter")
graph.add_edge("output_formatter", END)


app = graph.compile()

