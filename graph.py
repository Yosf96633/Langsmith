from langgraph.graph import StateGraph, END, START
from typing import TypedDict
from dotenv import load_dotenv
from langsmith import traceable
load_dotenv()


class graph_state(TypedDict, total=False):
    a: str
    b: str
    c: str



@traceable(name = "Node A")
def nodeA(state: graph_state):
    return {
        "a": "aaaaa",
    }

@traceable(name = "Node Bs")
def nodeB(state: graph_state):
    return {
        "b": "bbbbb",
    }

@traceable(name = "Node C")
def nodeC(state: graph_state):
    return {
        "c": "ccccc",
    }


graph = StateGraph(graph_state)
graph.add_node("nodeA", nodeA)
graph.add_node("nodeB", nodeB)
graph.add_node("nodeC", nodeC)
graph.add_edge(START, "nodeA").add_edge(
    "nodeA", "nodeB").add_edge("nodeB", "nodeC").add_edge("nodeC", END)


graph = graph.compile()
data = graph.invoke({})
print("Data", data)
    

    
    
    
