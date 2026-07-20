from langgraph.prebuilt import create_react_agent

from rag.llm import get_llm
from backend.tools.rag_tool import rag_search
from .prompts import COMMISSIONING_SYSTEM_PROMPT

commissioning_agent = create_react_agent(
    model=get_llm(),
    tools=[rag_search],
    prompt=COMMISSIONING_SYSTEM_PROMPT,
    name="commissioning_agent",
)