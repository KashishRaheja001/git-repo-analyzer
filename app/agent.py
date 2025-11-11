from langgraph.graph import StateGraph , START , END 
from app.nodes.teacher_nodes import generate_topic
from app.states.teacher_states import GenerateTopic


def Build_graph():
    g = StateGraph(GenerateTopic)
    g.add_node("teacher" , generate_topic)

    g.add_edge(START , "teacher")
    g.add_edge("teacher", END)

    return g.compile()
    
     