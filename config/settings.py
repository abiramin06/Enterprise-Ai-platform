import os
from dotenv import load_dotenv

load_dotenv()

class Settings:

    APP_NAME = os.getenv(
        "APP_NAME",
        "Enterprise AI Platform"
    )

    APP_ENV = os.getenv(
        "APP_ENV",
        "development"
    )

    DEBUG = os.getenv(
        "DEBUG",
        "False"
    ).lower() == "true"

    API_KEY = os.getenv("API_KEY", "")

    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
    OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "")

    DATABASE_URL = os.getenv("DATABASE_URL", "")

    EMBEDDING_MODEL = os.getenv(
        "EMBEDDING_MODEL",
        "sentence-transformers/all-MiniLM-L6-v2"
    )


settings = Settings()