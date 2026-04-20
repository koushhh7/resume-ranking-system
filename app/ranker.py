from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from .preprocessing import normalize_many


@dataclass
class CandidateScore:
    filename: str
    score: float


def rank_candidates(job_description: str, resumes: Iterable[tuple[str, str]]) -> list[CandidateScore]:
    """
    Ranks resumes against a job description using TF-IDF + cosine similarity.

    Args:
        job_description: Raw job description text.
        resumes: Iterable of tuples (filename, resume_text).
    """
    resume_pairs = list(resumes)
    if not resume_pairs:
        return []

    filenames = [name for name, _ in resume_pairs]
    resume_texts = [text for _, text in resume_pairs]

    corpus = [job_description, *resume_texts]
    corpus = normalize_many(corpus)

    vectorizer = TfidfVectorizer(ngram_range=(1, 2), stop_words="english")
    vectors = vectorizer.fit_transform(corpus)

    job_vector = vectors[0:1]
    resume_vectors = vectors[1:]

    similarities = cosine_similarity(job_vector, resume_vectors).flatten()
    scores = [CandidateScore(filename=fn, score=float(sc)) for fn, sc in zip(filenames, similarities)]
    scores.sort(key=lambda x: x.score, reverse=True)

    if len(scores) > 0:
        score_array = np.array([s.score for s in scores], dtype=float)
        min_score = float(score_array.min())
        max_score = float(score_array.max())
        if max_score > min_score:
            for s in scores:
                s.score = round(((s.score - min_score) / (max_score - min_score)) * 100, 2)
        else:
            for s in scores:
                s.score = 100.0

    return scores
