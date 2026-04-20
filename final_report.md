# JobFit AI: Resume Screening & Candidate Ranking System

## Project summary
This project is my attempt at building a simple resume screening tool that compares a job description with multiple resumes and ranks the candidates from best match to weakest match.

## What I built
- Resume text extraction for `.txt`, `.pdf`, and `.docx` files.
- Basic text cleaning in `app/preprocessing.py`.
- TF-IDF and cosine similarity ranking in `app/ranker.py`.
- A FastAPI backend in `app/main.py` with `/health` and `/rank-candidates`.
- A Streamlit front end in `streamlit_app.py` for uploading resumes and viewing the results.
- A notebook workflow in `project2_resume_screening.ipynb` where I tested the scoring, filters, evaluation, and explanations.

## How I cleaned the text
Before scoring the resumes, I converted the text to lowercase, removed punctuation, and normalized spacing so the matching would be more consistent. I also pulled out a few simple signals like skills, years of experience, education, and certifications.

## How the ranking works
The final score is based on a mix of:
- TF-IDF similarity between the resume and the job description,
- matched skills,
- years of experience,
- education,
- certifications.

If a candidate misses a required condition like minimum experience, location, or a key skill, the score is pushed down to 0.

## Demo results
Using the sample data in the notebook, the system gave these results:
- Precision@3: 0.6667
- Recall@3: 1.0000
- nDCG@3: 0.9639

The top candidate in the demo was `cand_001`.

## What I learned
- The hybrid approach works better than using similarity alone.
- A resume can look relevant on paper, but the hard filters still matter.
- Certifications and degrees help as tie-breakers when scores are close.

## Limits of the project
- TF-IDF is fast and easy to understand, but it is not as smart as a transformer model.
- Keyword matching can miss synonyms and different ways of writing the same thing.
- The evaluation here is based on a small demo set, so it is only a starting point.

## Output files
- `outputs/ranked_candidates.csv`
- `outputs/ranked_candidates.json`
- `outputs/evaluation_metrics.csv`
- `outputs/run_summary.json`

## How to run it
1. Start the backend with `uvicorn app.main:app --reload`
2. Open the interface with `streamlit run streamlit_app.py`
3. Paste a job description and upload resumes to see the ranking
