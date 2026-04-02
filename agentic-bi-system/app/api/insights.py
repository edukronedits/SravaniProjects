from fastapi import APIRouter
from app.services.analytics_service import AnalyticsService

router = APIRouter()

@router.get('/')
async def get_insights():
    return AnalyticsService().fetch_insights()
