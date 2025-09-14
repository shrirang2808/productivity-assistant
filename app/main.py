from fastapi import FastAPI
from app.routers import assistant

app = FastAPI(title="Productivity Assistant")

app.include_router(assistant.router, prefix="/assistant", tags=["Chat"])
