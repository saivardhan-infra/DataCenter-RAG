from langchain_core.messages import HumanMessage, SystemMessage

from rag.llm import get_llm
from .prompts import SUPERVISOR_SYSTEM_PROMPT


llm = get_llm()


AVAILABLE_AGENTS = [
    "qa",
    "compliance",
    "schedule",
    "commissioning",
]


def route_question(question: str) -> str:

    response = llm.invoke(
        [
            SystemMessage(content=SUPERVISOR_SYSTEM_PROMPT),
            HumanMessage(content=question)
        ]
    )

    output = response.content.strip().lower()

    # Extract only valid agent name
    for agent in AVAILABLE_AGENTS:
        if agent in output:
            return agent

    # If no agent matches
    return "none"