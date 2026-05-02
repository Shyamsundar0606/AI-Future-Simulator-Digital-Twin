import hashlib
import math


class LocalEmbeddingEngine:
    def __init__(self) -> None:
        self._model = None
        self._available = None

    @property
    def available(self) -> bool:
        if self._available is None:
            try:
                from sentence_transformers import SentenceTransformer

                self._model = SentenceTransformer("all-MiniLM-L6-v2")
                self._available = True
            except Exception:
                self._available = False
        return self._available

    def embed(self, texts: list[str]) -> list[list[float]]:
        if self.available and self._model:
            return self._model.encode(texts, normalize_embeddings=True).tolist()
        return [self._keyword_vector(text) for text in texts]

    def embedding_id(self, user_id: int, document_id: int, chunk_index: int, text: str) -> str:
        digest = hashlib.sha256(text.encode("utf-8", errors="ignore")).hexdigest()[:16]
        return f"u{user_id}-d{document_id}-c{chunk_index}-{digest}"

    def _keyword_vector(self, text: str, size: int = 128) -> list[float]:
        vector = [0.0] * size
        for token in text.lower().split():
            bucket = int(hashlib.sha256(token.encode()).hexdigest(), 16) % size
            vector[bucket] += 1.0
        norm = math.sqrt(sum(value * value for value in vector)) or 1.0
        return [value / norm for value in vector]


embedding_engine = LocalEmbeddingEngine()
