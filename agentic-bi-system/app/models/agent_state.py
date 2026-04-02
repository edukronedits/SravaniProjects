from pydantic import BaseModel

class AgentState(BaseModel):
    step: int
