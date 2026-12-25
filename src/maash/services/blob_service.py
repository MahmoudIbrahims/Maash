from fastapi import UploadFile
from maash.helper.config import get_settings
from maash.services.azure_clients import get_blob_service_client


def upload_files_to_blob(files_data: list[tuple[str, bytes]]) -> tuple[str, list[dict]]:
    settings = get_settings()
    container_name = settings.AZURE_STORAGE_CONTAINER
    container_client = get_blob_service_client().get_container_client(container_name)

    if not container_client.exists():
        container_client.create_container()

    uploaded = []
    for filename, content in files_data:
        blob_client = container_client.get_blob_client(filename)
        blob_client.upload_blob(content, overwrite=True)
        uploaded.append({"filename": filename, "size_bytes": len(content)})

    return container_name, uploaded


async def read_upload_files(files: list[UploadFile]) -> list[tuple[str, bytes]]:
    payload = []
    for file in files:
        content = await file.read()
        payload.append((file.filename or "unnamed", content))
    return payload


def list_blob_documents() -> tuple[str, list[dict]]:
    settings = get_settings()
    container_name = settings.AZURE_STORAGE_CONTAINER
    container_client = get_blob_service_client().get_container_client(container_name)

    if not container_client.exists():
        return container_name, []

    docs = [
        {
            "name": blob.name,
            "size": blob.size,
            "last_modified": blob.last_modified,
        }
        for blob in container_client.list_blobs()
    ]
    return container_name, docs