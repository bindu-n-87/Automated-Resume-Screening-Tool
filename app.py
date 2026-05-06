import streamlit as st
import os
import pandas as pd

from src.text_extractor import extract_text
from src.text_cleaner import clean_text
from src.scoring import compute_scores
from src.skill_extractor import extract_skills


# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(page_title="ATS Resume Screening Tool", layout="wide")

st.title("📄 AI-Powered Resume Screening System (ATS Simulation)")
st.write("Upload resumes and match them against job descriptions using NLP + TF-IDF")


# -----------------------------
# STATUS LABEL
# -----------------------------
def get_label(score):
    if score >= 0.75:
        return "Excellent Match"
    elif score >= 0.5:
        return "Good Match"
    elif score >= 0.2:
        return "Weak Match"
    else:
        return "No Match"


# -----------------------------
# JOB DESCRIPTION
# -----------------------------
job_description = st.text_area("📌 Enter Job Description")


# -----------------------------
# UPLOAD RESUMES
# -----------------------------
uploaded_files = st.file_uploader(
    "📂 Upload Resumes (PDF/DOCX)",
    type=["pdf", "docx"],
    accept_multiple_files=True
)


# -----------------------------
# RUN BUTTON
# -----------------------------
if st.button("🚀 Run ATS Screening"):

    if not uploaded_files or job_description.strip() == "":
        st.warning("Please upload resumes and enter job description")
    else:

        resumes = []
        names = []

        os.makedirs("temp", exist_ok=True)

        # -------------------------
        # EXTRACT RESUMES
        # -------------------------
        for file in uploaded_files:
            file_path = os.path.join("temp", file.name)

            with open(file_path, "wb") as f:
                f.write(file.read())

            text = extract_text(file_path)
            text = clean_text(text)

            resumes.append(text)
            names.append(file.name)

        # -------------------------
        # PROCESS JOB DESCRIPTION
        # -------------------------
        job_desc_clean = clean_text(job_description)

        # -------------------------
        # SCORING
        # -------------------------
        scores = compute_scores(resumes, job_desc_clean)

        # -------------------------
        # BUILD RESULTS
        # -------------------------
        results = []

        for i in range(len(names)):

            score = float(scores[i])
            status = get_label(score)

            skills = extract_skills(resumes[i])

            # Basic reasoning logic
            if score >= 0.5:
                reason = "Strong match with job requirements and relevant skills."
            elif score >= 0.2:
                reason = "Partial match. Some required skills present but gaps exist."
            else:
                reason = "Weak match. Major skill mismatch with job description."

            results.append({
                "Resume": names[i],
                "Score": round(score, 4),
                "Status": status,
                "Skills": ", ".join(skills) if skills else "None",
                "Reason": reason
            })

        # -------------------------
        # DATAFRAME
        # -------------------------
        df = pd.DataFrame(results)
        df = df.sort_values(by="Score", ascending=False)

        # -------------------------
        # TABLE VIEW (LIKE BEFORE)
        # -------------------------
        st.subheader("📊 ATS Ranking Table")
        st.dataframe(df[["Resume", "Score", "Status", "Skills"]], use_container_width=True)

        # -------------------------
        # DETAILED INSIGHTS SECTION
        # -------------------------
        st.subheader("🧠 Detailed Candidate Analysis")

        for _, row in df.iterrows():

            with st.expander(f"📄 {row['Resume']} - View Analysis"):

                st.markdown(f"### Score: {row['Score']}")
                st.markdown(f"**Status:** {row['Status']}")

                st.markdown("#### 🧠 Skills Extracted")
                st.write(row["Skills"])

                st.markdown("#### 📌 AI Reasoning")
                st.write(row["Reason"])

        # -------------------------
        # DOWNLOAD REPORT
        # -------------------------
        csv = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "⬇ Download Full Report",
            csv,
            "resume_screening_results.csv",
            "text/csv"
        )