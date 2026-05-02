from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.database import get_db
from app.db.models import KnowledgeChunk, KnowledgeDocument, User
from app.rag.document_loader import SUPPORTED_EXTENSIONS, load_document_text
from app.rag.embedding_engine import embedding_engine
from app.rag.rag_service import query_knowledge
from app.rag.text_chunker import chunk_text
from app.rag.vector_store import vector_store
from app.schemas.knowledge import (
    KnowledgeDocumentRead,
    KnowledgeQueryRequest,
    KnowledgeQueryResponse,
    KnowledgeUploadResponse,
)


router = APIRouter(prefix="/knowledge", tags=["knowledge"])

CATEGORIES = ["AI Engineer", "Cybersecurity", "Startup", "Product Management", "Data Science", "General Career"]
MAX_KNOWLEDGE_BYTES = 8 * 1024 * 1024


@router.post("/upload", response_model=KnowledgeUploadResponse)
async def upload_knowledge(
    category: str = Form("General Career"),
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> KnowledgeUploadResponse:
    extension = _extension(file.filename)
    if extension not in SUPPORTED_EXTENSIONS:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Upload PDF, TXT, or MD files only")
    if category not in CATEGORIES:
        category = "General Career"
    file_bytes = await file.read()
    if len(file_bytes) > MAX_KNOWLEDGE_BYTES:
        raise HTTPException(status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE, detail="Knowledge file must be 8MB or smaller")

    loaded = load_document_text(file.filename, file_bytes)
    if not loaded["raw_text"]:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="No readable text found in this document")

    document = KnowledgeDocument(
        user_id=current_user.id,
        filename=loaded["filename"],
        file_type=loaded["file_type"],
        category=category,
        raw_text=loaded["raw_text"],
    )
    db.add(document)
    db.flush()

    chunks = chunk_text(loaded["raw_text"], loaded["filename"])
    embeddings = embedding_engine.embed([chunk["chunk_text"] for chunk in chunks]) if chunks else []
    ids = []
    metadatas = []
    documents = []
    for chunk, embedding in zip(chunks, embeddings):
        embedding_id = embedding_engine.embedding_id(current_user.id, document.id, chunk["chunk_index"], chunk["chunk_text"])
        ids.append(embedding_id)
        documents.append(chunk["chunk_text"])
        metadatas.append(
            {
                "user_id": current_user.id,
                "document_id": document.id,
                "filename": document.filename,
                "category": document.category,
                "chunk_index": chunk["chunk_index"],
            }
        )
        db.add(
            KnowledgeChunk(
                document_id=document.id,
                user_id=current_user.id,
                chunk_index=chunk["chunk_index"],
                chunk_text=chunk["chunk_text"],
                embedding_id=embedding_id,
            )
        )
    document.total_chunks = len(chunks)
    vector_store.upsert(ids, embeddings, documents, metadatas)
    db.commit()
    return KnowledgeUploadResponse(filename=document.filename, category=document.category, chunks_created=len(chunks), upload_success=True)


@router.get("/documents", response_model=list[KnowledgeDocumentRead])
def list_documents(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> list[KnowledgeDocument]:
    return (
        db.query(KnowledgeDocument)
        .filter(KnowledgeDocument.user_id == current_user.id)
        .order_by(KnowledgeDocument.uploaded_at.desc())
        .all()
    )


@router.delete("/documents/{document_id}")
def delete_document(
    document_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> dict:
    document = (
        db.query(KnowledgeDocument)
        .filter(KnowledgeDocument.id == document_id, KnowledgeDocument.user_id == current_user.id)
        .first()
    )
    if not document:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Knowledge document not found")
    vector_store.delete_by_document(document.id)
    db.delete(document)
    db.commit()
    return {"deleted": True}


@router.post("/query", response_model=KnowledgeQueryResponse)
async def query(
    payload: KnowledgeQueryRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> KnowledgeQueryResponse:
    return await query_knowledge(db, current_user.id, payload.question)


@router.get("/categories", response_model=list[str])
def categories() -> list[str]:
    return CATEGORIES


def _extension(filename: str) -> str:
    dot = filename.rfind(".")
    return filename[dot:].lower() if dot >= 0 else ""
