from fastapi import FastAPI
from app.api import summarize, upload, validate

app = FastAPI(title='Medical Report Summarization')

app.include_router(summarize.router, prefix='/summarize')
app.include_router(upload.router, prefix='/upload')
app.include_router(validate.router, prefix='/validate')

@app.get('/health')
async def health():
    return {'status': 'ok'}
