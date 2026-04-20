from pydantic import BaseModel


class RankedCandidate(BaseModel):
    rank: int
    filename: str
    score: float


class RankingResponse(BaseModel):
    total_candidates: int
    rankings: list[RankedCandidate]
