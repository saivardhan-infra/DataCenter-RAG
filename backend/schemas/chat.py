from pydantic import BaseModel
from typing import Any


class ChatRequest(BaseModel):
    question: str



class ChatResponse(BaseModel):
    agent: str
    answer: str
    sources: list[Any] = []