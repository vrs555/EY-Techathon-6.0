import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from pathlib import Path

from app.handlers.webhook_handler import router as webhook_router
from app.models.session import init_database
from app.config import settings


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: Initialize database
    db_dir = Path(settings.DATABASE_PATH).parent
    db_dir.mkdir(parents=True, exist_ok=True)
    await init_database()
    print("✅ FINGUARD AI Started Successfully!")
    print(f"📱 WhatsApp Number: {settings.TWILIO_WHATSAPP_NUMBER}")
    yield
    # Shutdown
    print("👋 FINGUARD AI Shutting Down...")


app = FastAPI(
    title="FINGUARD AI",
    description="AI-Powered WhatsApp Loan Sales Chatbot for BFSI",
    version="1.0.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(webhook_router, prefix="/webhook", tags=["WhatsApp Webhook"])


@app.get("/")
async def root():
    return {
        "service": "FINGUARD AI",
        "status": "running",
        "version": "1.0.0",
        "description": "AI-Powered WhatsApp Loan Sales Chatbot"
    }


@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "finguard-ai"}