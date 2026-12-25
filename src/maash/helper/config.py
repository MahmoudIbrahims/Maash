from pathlib import Path
from typing import List, Optional
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parents[1]

class Settings(BaseSettings):

    APP_NAME: str
    APP_VERSION: str

    SEARCH_SERVICE_ENDPOINT:str
    SEARCH_SERVICE_QUERY_KEY:str
    SEARCH_INDEX_NAME:str
    #=======================================
    AZURE_OPENAI_ENDPOINT:str
    AZURE_OPENAI_API_KEY:str
    AZURE_OPENAI_DEPLOYMENT:str
    AZURE_OPENAI_MODEL_API_VERSION:str
    #========================================
    AZURE_OPENAI_EMBEDDING_ENDPOINT:str
    AZURE_OPENAI_EMBEDDING_KEY:str
    AZURE_OPENAI_EMBEDDING_DEPLOYMENT:str
    AZURE_OPENAI_EMBEDDING_API_VERSION:str

    AZURE_STORAGE_ACCOUNT:str
    AZURE_STORAGE_KEY:str
    AZURE_STORAGE_CONTAINER:str

    SEMANTIC_CONFIG_NAME:str
    
    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env.dev",
        extra="ignore",
    )


def get_settings() -> Settings:
    return Settings()