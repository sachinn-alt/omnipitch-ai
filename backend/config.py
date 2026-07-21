import os
from pathlib import Path
from dotenv import load_dotenv

# Base Directory setup
BASE_DIR = Path(__file__).resolve().parent

# Load .env file from backend directory if present
env_path = BASE_DIR / ".env"
load_dotenv(dotenv_path=env_path)

class Settings:
    PROJECT_NAME: str = "OmniPitch AI"
    VERSION: str = "1.0.0"
    
    # LLM Security Credentials
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    GROQ_API_KEY: str = os.getenv("GROQ_API_KEY", "")
    ANTHROPIC_API_KEY: str = os.getenv("ANTHROPIC_API_KEY", "")
    LLM_MODEL: str = os.getenv("LLM_MODEL", "")
    
    # Server Host & Port
    HOST: str = os.getenv("HOST", "0.0.0.0")
    PORT: int = int(os.getenv("PORT", "8000"))
    
    # Enable fallback mock streaming if no API key is provided for instant out-of-the-box demoing
    MOCK_MODE_IF_NO_KEY: bool = os.getenv("MOCK_MODE_IF_NO_KEY", "true").lower() == "true"

settings = Settings()
