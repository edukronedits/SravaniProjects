from fastapi import FastAPI
from app.api import query, insights, dashboard

app = FastAPI(title='Agentic Business Intelligence System')

app.include_router(query.router, prefix='/query')
app.include_router(insights.router, prefix='/insights')
app.include_router(dashboard.router, prefix='/dashboard')

@app.get('/health')
async def health():
    return {'status': 'ok'}
