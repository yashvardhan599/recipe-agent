from langchain_core.messages import AIMessage
from runnables import supervisor_runnable
from tools import (
    greeting_behavior,
    preference_behavior,
    recipe_behavior,
    step_behavior,
    feedback_behavior
)
from state import GraphState

TOOL_MAP = {
    "greeting_behavior": greeting_behavior,
    "preference_behavior": preference_behavior,
    "recipe_behavior": recipe_behavior,
    "step_behavior": step_behavior,
    "feedback_behavior": feedback_behavior
}


def supervisor_node(state: GraphState):
    messages = state["messages"]

    decision = supervisor_runnable(messages)
    decision_msg = decision["messages"][0]

    print("Supervisor decision:", decision_msg)

    if decision_msg.action == "FINISH":
        return {"messages": [AIMessage(content=decision_msg.query)]}

    tool = TOOL_MAP[decision_msg.action]
    tool_output = tool.invoke({"query": decision_msg.query})
    print(f"Tool answer that we got in node: {tool_output['message']}")

    generated_answer = tool_output['message']

    return {"messages": [AIMessage(content=generated_answer)]}
