from pathlib import Path

from app.core.config import get_settings


class LocalVectorStore:
    def __init__(self) -> None:
        self.persist_dir = Path("chroma_store")
        self._client = None
        self._collection = None

    @property
    def available(self) -> bool:
        try:
            import chromadb

            if self._client is None:
                self._client = chromadb.PersistentClient(path=str(self.persist_dir))
                self._collection = self._client.get_or_create_collection("career_knowledge")
            return True
        except Exception:
            return False

    def upsert(self, ids: list[str], embeddings: list[list[float]], documents: list[str], metadatas: list[dict]) -> None:
        if not self.available or not self._collection:
            return
        self._collection.upsert(ids=ids, embeddings=embeddings, documents=documents, metadatas=metadatas)

    def delete_by_document(self, document_id: int) -> None:
        if not self.available or not self._collection:
            return
        self._collection.delete(where={"document_id": document_id})


vector_store = LocalVectorStore()
