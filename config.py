"""
Application configuration.
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class Config:
    """Application configuration class."""
    
    # Project paths
    PROJECT_ROOT = Path(__file__).parent
    STATIC_DIR = PROJECT_ROOT / "static"
    
    # Server configuration
    HOST = "0.0.0.0"
    PORT = 8000
    RELOAD = True
    
    # Session configuration
    SESSION_SECRET_KEY = os.getenv(
        "SESSION_SECRET_KEY",
        "your-secret-key-here-change-in-production"
    )
    
    # API Configuration
    API_URL = os.getenv(
        "API_URL",
        "https://lawgptbysamir.thedevrelay.com/api/chat/completions"
    )
    AUTH_TOKEN = os.getenv("AUTH_TOKEN")
    MODEL_NAME = os.getenv("MODEL_NAME", "gpt-4.1-mini")
    COLLECTION_ID = os.getenv(
        "COLLECTION_ID",
        "f82a5604-fe7a-4bc4-8ef4-9ec735698da0"
    )
    COLLECTION_NAME = os.getenv(
        "COLLECTION_NAME",
        "Constitution of Pakistan"
    )
    
    # Conversation settings
    MAX_CONVERSATION_HISTORY = 5


# Create config instance
config = Config()
