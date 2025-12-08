"""
Configuration loader for the chatbot application.
Loads environment variables from .env file.
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Config:
    """Application configuration."""
    
    # Groq API Configuration
    GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
    
    # Database Configuration
    DATABASE_PATH = "chatbot.db"
    
    # Groq Model Configuration
    GROQ_MODEL = "llama-3.1-8b-instant"  # Fast and capable model
    
    @classmethod
    def validate(cls) -> bool:
        """Validate that all required configuration is present."""
        if not cls.GROQ_API_KEY or cls.GROQ_API_KEY == "your_groq_api_key_here":
            return False
        return True
    
    @classmethod
    def get_error_message(cls) -> str:
        """Get error message for missing configuration."""
        if not cls.GROQ_API_KEY or cls.GROQ_API_KEY == "your_groq_api_key_here":
            return "⚠️ API Key de Groq no configurada. Por favor, edita el archivo .env"
        return "Configuración inválida"
