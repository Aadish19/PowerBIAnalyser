# backend/app/config.py
from pydantic_settings import BaseSettings
from enum import Enum

class AIProvider(str, Enum):
    OPENAI = "openai"
    GEMINI = "gemini"

class Settings(BaseSettings):
    # AI Provider configuration
    AI_PROVIDER: str = "gemini"  # Default to Gemini
    
    # Gemini configuration
    GEMINI_API_KEY: str = ""
    GEMINI_MODEL: str = "gemini-1.5-flash-latest"
    
    # OpenAI configuration
    OPENAI_API_KEY: str = ""
    OPENAI_MODEL: str = "gpt-3.5-turbo"
    
    UPLOAD_DIR: str = "uploads"
    ALLOWED_ORIGINS: list = ["http://localhost:3000", "http://localhost:8000"]

    class Config:
        env_file = ".env"
        extra = "ignore"

    def get_current_api_key(self) -> str:
        """Get the API key for the current provider"""
        return self.GEMINI_API_KEY if self.AI_PROVIDER == "gemini" else self.OPENAI_API_KEY

    def get_current_model(self) -> str:
        """Get the model name for the current provider"""
        return self.GEMINI_MODEL if self.AI_PROVIDER == "gemini" else self.OPENAI_MODEL

settings = Settings()