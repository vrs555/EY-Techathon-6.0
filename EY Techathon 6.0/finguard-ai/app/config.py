import os
from pathlib import Path
from pydantic_settings import BaseSettings
from dotenv import load_dotenv
from pydantic_settings import BaseSettings
from pydantic import Field

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    # Twilio
    TWILIO_ACCOUNT_SID: str = os.getenv("TWILIO_ACCOUNT_SID", "")
    TWILIO_AUTH_TOKEN: str = os.getenv("TWILIO_AUTH_TOKEN", "")
    TWILIO_WHATSAPP_NUMBER: str = os.getenv("TWILIO_WHATSAPP_NUMBER", "")
    
    # Gemini
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
    
    # App
    APP_ENV: str = os.getenv("APP_ENV", "development")
    APP_DEBUG: bool = os.getenv("APP_DEBUG", "true").lower() == "true"
    APP_HOST: str = os.getenv("APP_HOST", "0.0.0.0")
    APP_PORT: int = int(os.getenv("APP_PORT", "8000"))
    
    # Database
    DATABASE_PATH: str = str(BASE_DIR / "database" / "sessions.db")
    #database_url: str = Field(..., env="database_url")
    
    # Loan Config
    MIN_INCOME: int = int(os.getenv("MIN_INCOME", "25000"))
    MAX_LOAN_MULTIPLIER_SALARIED: int = int(os.getenv("MAX_LOAN_MULTIPLIER_SALARIED", "15"))
    MAX_LOAN_MULTIPLIER_SELF_EMPLOYED: int = int(os.getenv("MAX_LOAN_MULTIPLIER_SELF_EMPLOYED", "10"))
    MIN_WORK_EXPERIENCE_SALARIED: int = int(os.getenv("MIN_WORK_EXPERIENCE_SALARIED", "1"))
    MIN_WORK_EXPERIENCE_SELF_EMPLOYED: int = int(os.getenv("MIN_WORK_EXPERIENCE_SELF_EMPLOYED", "2"))
    BASE_INTEREST_RATE: float = float(os.getenv("BASE_INTEREST_RATE", "10.5"))
    

    class Config:
        extra="allow"
        env_file = ".env"


settings = Settings()