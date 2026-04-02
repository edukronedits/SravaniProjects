from pydantic import BaseModel

class QueryModel(BaseModel):
    sql: str
