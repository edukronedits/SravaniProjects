from fastapi import FastAPI
from app.routes import chat, health, auth

app = FastAPI(
    title='AI-Powered Banking FAQ Chatbot',
    version='1.0',
    description='Provides an interactive FAQ chatbot over banking knowledge'
)

app.include_router(health.router)
app.include_router(auth.router, prefix='/auth')
app.include_router(chat.router, prefix='/chat')

@app.on_event('startup')
async def startup_event():
    app.state.llm_service = chat.LLM_SERVICE

@app.on_event('shutdown')
async def shutdown_event():
    if hasattr(app.state, 'llm_service'):
        await app.state.llm_service.close()
