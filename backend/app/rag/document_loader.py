import re


SUPPORTED_EXTENSIONS = {".pdf", ".txt", ".md"}


def load_document_text(filename: str, file_bytes: bytes) -> dict:
    extension = _extension(filename)
    if extension not in SUPPORTED_EXTENSIONS:
        raise ValueError("Supported knowledge files are PDF, TXT, and MD")
    if extension == ".pdf":
        text = _extract_pdf(file_bytes)
    else:
        text = file_bytes.decode("utf-8", errors="ignore")
    return {
        "filename": filename,
        "file_type": extension.lstrip("."),
        "raw_text": clean_text(text),
    }


def clean_text(text: str) -> str:
    text = text.replace("\x00", " ")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def _extract_pdf(file_bytes: bytes) -> str:
    if not file_bytes.startswith(b"%PDF"):
        raise ValueError("Uploaded file is not a valid PDF")
    import fitz

    chunks = []
    with fitz.open(stream=file_bytes, filetype="pdf") as document:
        for page in document:
            chunks.append(page.get_text("text"))
    return "\n".join(chunks)


def _extension(filename: str) -> str:
    dot = filename.rfind(".")
    return filename[dot:].lower() if dot >= 0 else ""
