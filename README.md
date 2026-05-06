# Automated Resume Screening Tool (ATS Simulation)

## Project Overview
This project is an AI-powered Automated Resume Screening System that simulates how modern ATS (Applicant Tracking Systems) work in real companies.

It extracts resume content, processes it using NLP techniques, compares it with job descriptions, and ranks candidates based on relevance.

---

## Problem Statement
HR teams receive hundreds of resumes for each job posting. Manual screening is:
- Time-consuming
- Prone to bias
- Inefficient

This system automates resume shortlisting using NLP.

---

## Key Features
- PDF & DOCX resume parsing
- Text cleaning and preprocessing
- TF-IDF based similarity scoring
- Resume ranking system
- Skill extraction module
- Explainable AI reasoning for each decision
- Streamlit interactive dashboard
- Downloadable HR report (CSV)

---

## Tech Stack
- Python
- Pandas
- Scikit-learn
- TF-IDF Vectorization
- Cosine Similarity
- Streamlit
- PDFPlumber
- python-docx

---

## Project Structure
resumes/ Sample resumes
data/ Job descriptions
src/ Core logic modules
outputs/ Generated reports
app.py Streamlit UI
main.py CLI version

---

## How It Works
1. Upload resumes
2. Enter job description
3. System extracts text
4. Cleans and processes data
5. Converts text into vectors (TF-IDF)
6. Computes similarity scores
7. Ranks candidates
8. Shows explanation + skills
9. Generates downloadable report

---

## Output Example
- Resume Score
- Match Status (Excellent / Good / Weak)
- Extracted Skills
- AI Reasoning
- Ranked Table

---

## How to Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

---

## Future Improvements

- Add BERT-based semantic matching
- Integrate real ATS APIs
- Add authentication system
- Deploy on cloud (Streamlit Cloud / Render)

---

## Author

Bindu P

---

## Use Case

- HR Tech Automation
- Recruitment Analytics
- NLP Portfolio Project
- Internship / Job Applications
