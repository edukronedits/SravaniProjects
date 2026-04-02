from fastapi import APIRouter
from app.services.sql_service import SQLService

router = APIRouter()

@router.post('/')
async def run_query(sql: str):
    return SQLService().execute(sql)
