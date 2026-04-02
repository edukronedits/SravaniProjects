from pydantic import BaseModel
from typing import List, Dict

class ConversationEntry(BaseModel):
    question: str
    answer: str

class ConversationModel(BaseModel):
    session_id: str
    history: List[ConversationEntry]
