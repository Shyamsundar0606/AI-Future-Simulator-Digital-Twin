from sqlalchemy.orm import Session

from app.core.llm_client import ollama_client
from app.rag.retrieval_engine import retrieve_relevant_chunks


async def query_knowledge(db: Session, user_id: int, question: str) -> dict:
    chunks = retrieve_relevant_chunks(db, user_id, question)
    context = "\n\n".join(f"[{item['filename']}] {item['chunk_text']}" for item in chunks)
    fallback = {
        "answer": _fallback_answer(chunks),
        "sources": chunks,
        "relevant_chunks": chunks,
    }
    if not chunks:
        return fallback
    llm_output = await ollama_client.generate(_prompt(question, context), fallback=fallback)
    return {
        "answer": llm_output.get("answer") if isinstance(llm_output, dict) else fallback["answer"],
        "sources": chunks,
        "relevant_chunks": chunks,
    }


def retrieve_for_simulation(db: Session, user_id: int, path_title: str, profile_summary: str) -> dict:
    question = f"{path_title} roadmap required skills career advice {profile_summary}"
    chunks = retrieve_relevant_chunks(db, user_id, question)
    return {
        "query": question,
        "context": "\n\n".join(f"{item['filename']} ({item['category']}): {item['chunk_text']}" for item in chunks),
        "sources": chunks,
    }


def _fallback_answer(chunks: list[dict]) -> str:
    if not chunks:
        return "No relevant career knowledge found yet. Upload documents to build your local knowledge base."
    bullets = [f"- {item['filename']}: {item['chunk_text'][:220]}" for item in chunks]
    return "Relevant local knowledge found:\n" + "\n".join(bullets)


def _prompt(question: str, context: str) -> str:
    return f"""
You are a local career intelligence RAG assistant. Return valid JSON with key "answer".
Question: {question}
Use only this local context:
{context}
"""
