from __future__ import annotations

from pathlib import Path

from docx import Document
from pypdf import PdfReader


class UnsupportedFileTypeError(ValueError):
    pass


def extract_text(filename: str, content: bytes) -> str:
    ext = Path(filename).suffix.lower()
    if ext == ".txt":
        return content.decode("utf-8", errors="ignore")
    if ext == ".pdf":
        return _extract_pdf_text(content)
    if ext == ".docx":
        return _extract_docx_text(content)
    raise UnsupportedFileTypeError("Supported file types are: .txt, .pdf, .docx")


def _extract_pdf_text(content: bytes) -> str:
    import io

    reader = PdfReader(io.BytesIO(content))
    chunks: list[str] = []
    for page in reader.pages:
        chunks.append(page.extract_text() or "")
    return "\n".join(chunks)


def _extract_docx_text(content: bytes) -> str:
    import io

    doc = Document(io.BytesIO(content))
    return "\n".join(p.text for p in doc.paragraphs)
