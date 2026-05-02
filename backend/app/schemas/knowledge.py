from datetime import datetime

from pydantic import BaseModel


class KnowledgeDocumentRead(BaseModel):
    id: int
    user_id: int
    filename: str
    file_type: str
    category: str
    total_chunks: int
    uploaded_at: datetime

    class Config:
        from_attributes = True


class KnowledgeUploadResponse(BaseModel):
    filename: str
    category: str
    chunks_created: int
    upload_success: bool


class KnowledgeQueryRequest(BaseModel):
    question: str


class KnowledgeSource(BaseModel):
    document_id: int | None = None
    filename: str
    category: str
    chunk_index: int | None = None
    chunk_text: str
    relevance: float


class KnowledgeQueryResponse(BaseModel):
    answer: str
    sources: list[KnowledgeSource]
    relevant_chunks: list[KnowledgeSource]
