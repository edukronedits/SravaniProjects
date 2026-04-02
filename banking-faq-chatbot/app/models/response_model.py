from pydantic import BaseModel
from typing import Optional, Dict

class ChatResponse(BaseModel):
    answer: str
    source: str
    metadata: Optional[Dict[str, str]] = None
