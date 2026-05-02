def chunk_text(text: str, filename: str, chunk_size: int = 800, overlap: int = 120) -> list[dict]:
    clean = text.strip()
    if not clean:
        return []
    chunks = []
    start = 0
    index = 0
    while start < len(clean):
        end = min(len(clean), start + chunk_size)
        chunk = clean[start:end].strip()
        if chunk:
            chunks.append({"chunk_index": index, "chunk_text": chunk, "source_filename": filename})
            index += 1
        if end >= len(clean):
            break
        start = max(0, end - overlap)
    return chunks
