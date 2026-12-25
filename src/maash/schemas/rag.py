from typing import Optional
from pydantic import BaseModel, Field


class SearchRequest(BaseModel):
    query: str = Field(..., min_length=1)
    top_k: int = Field(default=8, ge=1, le=50)


class AskRequest(BaseModel):
    question: str = Field(..., min_length=1)
    top_k: int = Field(default=8, ge=1, le=50)


class SourceItem(BaseModel):
    title: str
    url: Optional[str] = None
    score: Optional[float] = None


class AskResponse(BaseModel):
    question: str
    answer: str
    sources: list[SourceItem]


class UploadedFileItem(BaseModel):
    filename: str
    size_bytes: int


class UploadResponse(BaseModel):
    container: str
    count: int
    uploaded: list[UploadedFileItem]