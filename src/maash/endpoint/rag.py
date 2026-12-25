import logging
from fastapi import APIRouter, HTTPException
from maash.schemas.rag import AskRequest, AskResponse, SearchRequest
from maash.services.rag_service import generate_rag_answer, hybrid_search

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/v1", tags=["RAG"])


@router.post("/rag/search")
def search_docs(payload: SearchRequest):
    try:
        docs = hybrid_search(payload.query, top_k=payload.top_k)
        return {"query": payload.query, "count": len(docs), "results": docs}
    except Exception as exc:
        logger.exception("RAG search failed")
        raise HTTPException(status_code=500, detail="Search operation failed.") from exc


@router.post("/chat/ask", response_model=AskResponse)
def ask_rag(payload: AskRequest):
    try:
        docs = hybrid_search(payload.question, top_k=payload.top_k)
        answer, sources = generate_rag_answer(payload.question, docs)
        return AskResponse(question=payload.question, answer=answer, sources=sources)
    except Exception as exc:
        logger.exception("RAG ask failed")
        raise HTTPException(status_code=500, detail="Failed to generate answer.") from exc