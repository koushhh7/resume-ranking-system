# Project 2: AI Resume Screening & Candidate Ranking System

This project implements **Option 2** from your capstone PDF:
- NLP preprocessing
- TF-IDF + cosine similarity scoring
- Candidate ranking algorithm
- Backend API
- Basic frontend for resume upload and ranking display

## 1) Setup

1. Create/activate virtual environment (already created as `.venv` in this workspace).
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## 2) Run Backend API

```bash
uvicorn app.main:app --reload
```

API will run at `http://127.0.0.1:8000`.

- Health check: `GET /health`
- Ranking endpoint: `POST /rank-candidates`
  - Form field: `job_description` (text)
  - Files field: `resumes` (multiple `.txt/.pdf/.docx`)

## 3) Run Frontend

Open [web/index.html](web/index.html) in a browser.  
(Or serve it with any static server.)

## 4) How Ranking Works

1. Normalize text (lowercase, remove punctuation, normalize spaces)
2. Build TF-IDF vectors for job description + resumes
3. Compute cosine similarity of each resume to the job description
4. Sort descending and scale scores to 0-100

## 5) Suggested Final Deliverables

- Source code repo (this project)
- Screenshots of frontend + API testing
- Final report: [final_report.md](final_report.md)
- Generated artifacts in [outputs/](outputs)

## 6) Final Notes

- The notebook [project2_resume_screening.ipynb](project2_resume_screening.ipynb) contains the full end-to-end workflow.
- The Streamlit UI is in [streamlit_app.py](streamlit_app.py).
- The FastAPI backend is in [app/main.py](app/main.py).

## 7) Next Improvements (for higher marks)

- Skill extraction with weighted dictionaries
- Synonym handling (e.g., `NLP` vs `Natural Language Processing`)
- Better PDF parsing cleanup
- Evaluation on labeled dataset (Precision@K, nDCG)
- Authentication + database storage + dashboard
