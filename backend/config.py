"""Configuration management for the backend."""

import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    """Application settings."""
    
    # API Configuration
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
    GEMINI_MODEL: str = "gemini-1.5-flash"
    
    # Server Configuration
    HOST: str = os.getenv("HOST", "0.0.0.0")
    PORT: int = int(os.getenv("PORT", "8000"))
    
    # CORS Configuration
    CORS_ORIGINS: list = [
        "http://localhost:5173",  # Vite default
        "http://localhost:3000",  # React default
        "http://127.0.0.1:5173",
        "http://127.0.0.1:3000",
    ]
    
    # Generation Settings
    DEFAULT_QUESTION_COUNT: int = 5
    MIN_QUESTION_COUNT: int = 1
    MAX_QUESTION_COUNT: int = 20
    TEMPERATURE: float = 0.7
    
    # Difficulty Levels
    DIFFICULTY_LEVELS: list = ["easy", "medium", "hard", "mixed"]
    
    def validate(self) -> None:
        """Validate required settings."""
        if not self.GEMINI_API_KEY:
            raise ValueError(
                "GEMINI_API_KEY is required. "
                "Please set it in your .env file. "
                "Get your API key from: https://makersuite.google.com/app/apikey"
            )


settings = Settings()
