import logging
from fastapi import APIRouter, File, HTTPException, UploadFile
from maash.schemas.rag import UploadResponse
from maash.services.blob_service import list_blob_documents, read_upload_files, upload_files_to_blob

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/v1/documents", tags=["Documents"])


@router.post("/upload", response_model=UploadResponse)
async def upload_documents(files: list[UploadFile] = File(...)):
    try:
        files_data = await read_upload_files(files)
        container, uploaded = upload_files_to_blob(files_data)
        return UploadResponse(container=container, count=len(uploaded), uploaded=uploaded)
    except Exception as exc:
        logger.exception("Failed to upload documents")
        raise HTTPException(status_code=500, detail="Failed to upload documents.") from exc


@router.get("")
def get_documents():
    try:
        container, docs = list_blob_documents()
        return {"container": container, "count": len(docs), "documents": docs}
    except Exception as exc:
        logger.exception("Failed to list documents")
        raise HTTPException(status_code=500, detail="Failed to list documents.") from exc