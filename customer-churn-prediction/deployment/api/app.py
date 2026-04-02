from fastapi import FastAPI
from deployment.api.routes import router

app = FastAPI()
app.include_router(router)
