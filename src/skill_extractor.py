import re

# Predefined skill dictionary (you can expand later)
SKILL_SET = [
    "python", "sql", "excel", "machine learning",
    "deep learning", "data analysis", "statistics",
    "pandas", "numpy", "power bi", "tableau",
    "flask", "django", "nlp", "tensorflow",
    "scikit-learn", "git", "linux"
]


def extract_skills(text):
    """
    Extracts skills from resume text using keyword matching.
    Returns a list of matched skills.
    """

    text = text.lower()

    found_skills = set()

    for skill in SKILL_SET:
        # Use regex to avoid partial word mismatches
        pattern = r"\b" + re.escape(skill) + r"\b"

        if re.search(pattern, text):
            found_skills.add(skill)

    return sorted(list(found_skills))


def skill_score(extracted_skills, required_skills):
    """
    Optional helper:
    Calculates skill match percentage.
    """

    if not required_skills:
        return 0

    matched = set(extracted_skills).intersection(set(required_skills))

    return len(matched) / len(required_skills)