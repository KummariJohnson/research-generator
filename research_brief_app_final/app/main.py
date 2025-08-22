from fastapi import FastAPI
from app.routes import router

app = FastAPI(title="Research Brief API")

app.include_router(router, prefix="/api")
