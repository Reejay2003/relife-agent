"""
Configuration Settings V2
Playwright-based approach with minimal API keys
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Settings:
    # LLM Configuration (Groq - Free with no quota limits!)
    GROQ_API_KEY: str | None = os.getenv("GROQ_API_KEY")
    LLM_MODEL: str = os.getenv("LLM_MODEL", "llama-3.3-70b-versatile")

    # Playwright Credentials (no API keys!)
    GMAIL_EMAIL: str | None = os.getenv("GMAIL_EMAIL")
    GMAIL_PASSWORD: str | None = os.getenv("GMAIL_PASSWORD")
    
    SPOTIFY_EMAIL: str | None = os.getenv("SPOTIFY_EMAIL")
    SPOTIFY_PASSWORD: str | None = os.getenv("SPOTIFY_PASSWORD")

    # Optional: Web Search APIs (only if needed)
    SERPAPI_KEY: str | None = os.getenv("SERPAPI_KEY")
    TAVILY_KEY: str | None = os.getenv("TAVILY_KEY")

    # Database
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///relife_agent.db")

    # Playwright settings
    PLAYWRIGHT_HEADLESS: bool = os.getenv("PLAYWRIGHT_HEADLESS", "true").lower() == "true"
    PLAYWRIGHT_TIMEOUT: int = int(os.getenv("PLAYWRIGHT_TIMEOUT", "30000"))

    # Debug mode
    DEBUG: bool = os.getenv("DEBUG", "false").lower() == "true"