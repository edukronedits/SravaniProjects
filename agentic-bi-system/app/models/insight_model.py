from pydantic import BaseModel

class InsightModel(BaseModel):
    trend: str
