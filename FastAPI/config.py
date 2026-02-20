# This handles all the "settings" for the web server, like which frontends are allowed to talk to it.
# FastAPI/config.py

# FastAPI/config.py
import os
from pydantic_settings import BaseSettings
from dotenv import load_dotenv

load_dotenv()

class Settings(BaseSettings):
    """
    Handles application configuration. 
    Pydantic automatically reads these from your .env file.
    """
    APP_NAME: str = "Code Llama RAG API"
    DEBUG: bool = True
    
    # Origins for CORS (React frontend URL)
    ALLOWED_ORIGINS: list = [
        os.getenv("FRONTEND_URL", "http://localhost:3000"),
        "http://localhost:5173" # Common for Vite/React
    ]

# Global settings instance
settings = Settings()