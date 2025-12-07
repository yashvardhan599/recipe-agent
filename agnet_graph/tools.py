from typing import Optional, List

from langchain_core.tools import tool
from pydantic import Field, BaseModel

from llm_model import llm
from prompt import (
    GREETING_AGENT_PROMPT,
    PREFERENCE_AGENT_PROMPT,
    RECIEPE_PROMPT,
    STEP_BY_STEP_AGENT_PROMPT,
    FEEDBACK_COLLECTOR_AGENT_PROMPT
)
import json


# HELPER FUNCTION

def run_agent(prompt, query):
    messages = [
        {"role": "system", "content": prompt},
        {"role": "user", "content": query}
    ]

    result = llm.invoke(messages)
    return result


# TOOLS

@tool(description="Use this when the user greets, says hello, or starts the conversation. Generates a warm chef-style greeting.")
def greeting_behavior(query: str) -> dict:
    answer = run_agent(GREETING_AGENT_PROMPT, query)
    return {"message": answer.content}



# Pydantic schema for preferencee
class CookingPreferencesSchema(BaseModel):
    query: str = Field(
        "",
        description="The user's original query or message."
    )
    number_of_people: Optional[int] = None
    spice_level: Optional[str] = None
    region_preference: Optional[str] = None
    preference_type: Optional[str] = None
    allergies_or_dislikes: Optional[List[str]] = None



@tool(
    description=(
        "Use this when the user provides food preferences, dietary requirements, "
        "or details about what they want to eat. Extract and structure information "
        "like number of people, spice level, cuisine/region, dish type, allergies, "
        "or dislikes. Do not ask repeatedly if they disagree for anything"
    ),
    args_schema=CookingPreferencesSchema
)
def preference_behavior(
    query: str,
    number_of_people: int = None,
    spice_level: str = None,
    region_preference: str = None,
    preference_type: str = None,
    allergies_or_dislikes: List[str] = None
):
    combined = {
        "query": query,
        "number_of_people": number_of_people,
        "spice_level": spice_level,
        "region_preference": region_preference,
        "preference_type": preference_type,
        "allergies_or_dislikes": allergies_or_dislikes
    }

    answer = run_agent(PREFERENCE_AGENT_PROMPT, json.dumps(combined))
    return {"message": answer.content}


@tool(description="Use this when the user asks for a recipe. Generates a personalized recipe based on preferences.")
def recipe_behavior(query: str) -> dict:
    answer = run_agent(RECIEPE_PROMPT, query)
    return {"message": answer.content}


@tool(description="Use this when the user wants detailed, step-by-step cooking instructions for a dish.")
def step_behavior(query: str) -> dict:
    answer = run_agent(STEP_BY_STEP_AGENT_PROMPT, query)
    return {"message": answer.content}


@tool(description="Use this when the user happy with the dish and thanks us for helping then ask them to gives feedback about a dish or the cooking experience. Extract structured feedback.")
def feedback_behavior(query: str) -> dict:
    answer = run_agent(FEEDBACK_COLLECTOR_AGENT_PROMPT, query)
    return {"message": answer.content}
