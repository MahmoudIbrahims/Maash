from functools import lru_cache
from azure.core.credentials import AzureKeyCredential
from azure.search.documents import SearchClient
from azure.storage.blob import BlobServiceClient
from openai import AzureOpenAI

from maash.helper.config import get_settings


@lru_cache
def get_blob_service_client() -> BlobServiceClient:
    settings = get_settings()
    return BlobServiceClient(
        account_url=f"https://{settings.AZURE_STORAGE_ACCOUNT}.blob.core.windows.net",
        credential=settings.AZURE_STORAGE_KEY,
    )


@lru_cache
def get_search_client() -> SearchClient:
    settings = get_settings()
    return SearchClient(
        endpoint=settings.SEARCH_SERVICE_ENDPOINT,
        index_name=settings.SEARCH_INDEX_NAME,
        credential=AzureKeyCredential(settings.SEARCH_SERVICE_QUERY_KEY),
    )


@lru_cache
def get_chat_client() -> AzureOpenAI:
    settings = get_settings()
    return AzureOpenAI(
        api_key=settings.AZURE_OPENAI_API_KEY,
        api_version=settings.AZURE_OPENAI_MODEL_API_VERSION,
        azure_endpoint=settings.AZURE_OPENAI_ENDPOINT,
    )


@lru_cache
def get_embedding_client() -> AzureOpenAI:
    settings = get_settings()
    return AzureOpenAI(
        api_key=settings.AZURE_OPENAI_EMBEDDING_KEY,
        api_version=settings.AZURE_OPENAI_EMBEDDING_API_VERSION,
        azure_endpoint=settings.AZURE_OPENAI_EMBEDDING_ENDPOINT,
    )