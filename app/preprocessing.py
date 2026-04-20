import re
from typing import Iterable


def normalize_text(text: str) -> str:
    """Lowercase, remove punctuation/special symbols, and normalize spaces."""
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def normalize_many(texts: Iterable[str]) -> list[str]:
    return [normalize_text(t or "") for t in texts]
