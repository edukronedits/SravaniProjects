from fastapi import APIRouter
from app.services.evaluation_service import validate_summary

router = APIRouter()

@router.post('/')
async def validate(text: str, summary: str):
    score = validate_summary(text, summary)
    return {'score': score}
