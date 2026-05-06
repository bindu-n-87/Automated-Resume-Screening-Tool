import os
import pandas as pd

from src.text_extractor import extract_text
from src.text_cleaner import clean_text
from src.scoring import compute_scores


RESUME_FOLDER = "resumes"


def load_resumes():
    resumes = []
    names = []

    for file in os.listdir(RESUME_FOLDER):
        path = os.path.join(RESUME_FOLDER, file)

        text = extract_text(path)
        text = clean_text(text)

        resumes.append(text)
        names.append(file)

    return names, resumes


def load_job_description():
    with open("data/job_description.txt", "r", encoding="utf-8") as f:
        return clean_text(f.read())


def main():

    names, resumes = load_resumes()
    job_description = load_job_description()

    scores = compute_scores(resumes, job_description)

    results = []

    for i in range(len(names)):
        score = float(scores[i])

        status = "Shortlisted" if score >= 0.2 else "Rejected"

        results.append({
            "Resume Name": names[i],
            "Score": round(score, 4),
            "Status": status
        })

    # Sort by score
    df = pd.DataFrame(results)
    df = df.sort_values(by="Score", ascending=False)

    # Save output
    os.makedirs("outputs", exist_ok=True)
    output_path = "outputs/resume_screening_results.csv"
    df.to_csv(output_path, index=False)

    print("\n🔹 FINAL RANKED RESULTS\n")
    print(df)

    print(f"\n✅ Report saved at: {output_path}")


if __name__ == "__main__":
    main()