# JobFit AI Presentation Outline

## 1. Title Slide
- Project name: JobFit AI
- Subtitle: AI Resume Screening & Candidate Ranking System
- Your name, class, date

## 2. Problem Statement
- I wanted to build a tool that helps reduce the time spent manually checking resumes.
- The idea is to rank candidates based on how well they match a job description.
- I also wanted the system to stay simple and easy to understand.

## 3. Solution Overview
- Resume text extraction from `.txt`, `.pdf`, and `.docx`
- Text cleaning and preprocessing
- TF-IDF + cosine similarity for matching
- Rule-based checks for skills, experience, location, and degree

## 4. System Demo
- Paste a job description
- Upload multiple resumes
- Show the ranking table
- Point out why the top candidate ranked higher

## 5. Evaluation
- Precision@3: 0.6667
- Recall@3: 1.0000
- nDCG@3: 0.9639
- Mention that the results are from a small demo label set

## 6. Key Takeaways
- Hybrid scoring works better than similarity alone.
- Hard filters are useful for keeping the results realistic.
- The project is practical for a lightweight screening workflow.

## Screenshot Checklist
- Frontend home screen
- Job description + uploaded resumes
- Ranked output table
- Backend API health check
- Notebook evaluation metrics

## Short Closing Line
- “This project shows a simple end-to-end resume screening workflow, from cleaning the text to ranking the candidates and displaying the results.”
