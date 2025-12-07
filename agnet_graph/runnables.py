from pydantic import BaseModel, Field
from typing import Literal
from llm_model import llm
from tools import (
    greeting_behavior,
    preference_behavior,
    recipe_behavior,
    chat_behavior,
    step_behavior,
    feedback_behavior
)

# Actual tool objects coming from @tool decorators
TOOLS = [
    greeting_behavior,
    preference_behavior,
    recipe_behavior,
    chat_behavior,
    step_behavior,
    feedback_behavior
]


class SupervisorOutput(BaseModel):
    """
    Schema returned by the Supervisor LLM.
    """

    action: Literal[
        "greeting_behavior",
        "preference_behavior",
        "recipe_behavior",
        "chat_behavior",
        "step_behavior",
        "feedback_behavior",
        "FINISH"
    ] = Field(..., description="Which behavior/tool to run next.")

    reason: str = Field(..., description="Short explanation for choosing this action.")

    query: str = Field(
        ...,
        description="The user query that should be forwarded to the selected behavior."
    )


def supervisor_runnable(state):
    """
    Run the supervisor model that decides which behavior should be used next.
    """
    messages = state.messages

    structured = llm.with_structured_output(
        SupervisorOutput,
        method="json_schema"
    )

    # Pass all actual tools to LLM
    return structured.invoke(messages, tools=TOOLS)
