from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages
from typing import TypedDict, Annotated


class GraphState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]
