
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.translation import router

app = FastAPI(
    title="LinguaFlow AI",
    description="A multilingual AI-powered translation platform",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(router)


@app.get("/")
async def home():
    return {
        "message": "Welcome to LinguaFlow AI",
        "status": "running"
    }


@app.get("/api/health")
async def health():
    return {
        "status": "healthy",
        "application": "LinguaFlow AI"
    }
