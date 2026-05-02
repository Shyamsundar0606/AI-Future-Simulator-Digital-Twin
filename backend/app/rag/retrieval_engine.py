import math
from collections import Counter

from sqlalchemy.orm import Session

from app.db.models import KnowledgeChunk, KnowledgeDocument
from app.rag.embedding_engine import embedding_engine


def retrieve_relevant_chunks(db: Session, user_id: int, query: str, top_k: int = 4) -> list[dict]:
    chunks = (
        db.query(KnowledgeChunk, KnowledgeDocument)
        .join(KnowledgeDocument, KnowledgeChunk.document_id == KnowledgeDocument.id)
        .filter(KnowledgeChunk.user_id == user_id)
        .all()
    )
    if not chunks:
        return []

    query_vector = embedding_engine.embed([query])[0]
    scored = []
    for chunk, document in chunks:
        chunk_vector = embedding_engine.embed([chunk.chunk_text])[0]
        vector_score = _cosine(query_vector, chunk_vector)
        keyword_score = _keyword_score(query, chunk.chunk_text)
        score = round(max(vector_score, keyword_score), 4)
        if score > 0:
            scored.append(
                {
                    "document_id": document.id,
                    "filename": document.filename,
                    "category": document.category,
                    "chunk_index": chunk.chunk_index,
                    "chunk_text": chunk.chunk_text,
                    "relevance": score,
                }
            )
    return sorted(scored, key=lambda item: item["relevance"], reverse=True)[:top_k]


def _cosine(a: list[float], b: list[float]) -> float:
    if not a or not b:
        return 0.0
    return sum(x * y for x, y in zip(a, b)) / ((math.sqrt(sum(x * x for x in a)) or 1.0) * (math.sqrt(sum(y * y for y in b)) or 1.0))


def _keyword_score(query: str, text: str) -> float:
    query_tokens = Counter(token.strip(".,:;()[]").lower() for token in query.split() if len(token) > 2)
    text_tokens = set(token.strip(".,:;()[]").lower() for token in text.split())
    if not query_tokens:
        return 0.0
    matches = sum(count for token, count in query_tokens.items() if token in text_tokens)
    return matches / max(1, sum(query_tokens.values()))
