from langgraph.graph import START, END, StateGraph
from langgraph.checkpoint.memory import MemorySaver
from nodes import supervisor_node
from state import GraphState

class ChefGraph:
    @staticmethod
    def build_and_compile():
        graph = StateGraph(GraphState)

        graph.add_node("supervisor_node", supervisor_node)

        graph.add_edge(START, "supervisor_node")
        graph.add_edge("supervisor_node", END)

        return graph.compile(checkpointer=MemorySaver())
