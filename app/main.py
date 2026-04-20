from __future__ import annotations

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware

from .parsers import UnsupportedFileTypeError, extract_text
from .ranker import rank_candidates
from .schemas import RankedCandidate, RankingResponse

app = FastAPI(title="AI Resume Screening & Candidate Ranking API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/rank-candidates", response_model=RankingResponse)
async def rank_candidates_endpoint(
    job_description: str = Form(...),
    resumes: list[UploadFile] = File(...),
) -> RankingResponse:
    if not job_description.strip():
        raise HTTPException(status_code=400, detail="job_description is required")

    parsed_resumes: list[tuple[str, str]] = []
    for resume in resumes:
        content = await resume.read()
        if not content:
            continue
        try:
            text = extract_text(resume.filename or "unknown.txt", content)
        except UnsupportedFileTypeError as e:
            raise HTTPException(status_code=400, detail=f"{resume.filename}: {e}") from e
        parsed_resumes.append((resume.filename or "unknown.txt", text))

    if not parsed_resumes:
        raise HTTPException(status_code=400, detail="At least one non-empty resume is required")

    scores = rank_candidates(job_description, parsed_resumes)
    rankings = [
        RankedCandidate(rank=i + 1, filename=item.filename, score=item.score)
        for i, item in enumerate(scores)
    ]

    return RankingResponse(total_candidates=len(rankings), rankings=rankings)
