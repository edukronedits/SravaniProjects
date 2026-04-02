from fastapi import APIRouter, HTTPException
from app.models.report_model import ReportInput
from app.models.summary_model import SummaryOutput
from app.services.summarization_service import summarizer

router = APIRouter()

@router.post('/', response_model=SummaryOutput)
async def create_summary(payload: ReportInput):
    text = payload.text
    if not text:
        raise HTTPException(status_code=400, detail='Report text is required')
    summary = summarizer.summarize(text)
    return SummaryOutput(summary=summary)
