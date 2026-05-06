from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def compute_scores(resume_texts, job_description):
    """
    Returns similarity score between each resume and job description
    """

    # Combine all documents
    documents = resume_texts + [job_description]

    # Convert text → vectors
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(documents)

    # Compare job description with all resumes
    similarity_scores = cosine_similarity(
        tfidf_matrix[-1],
        tfidf_matrix[:-1]
    )

    return similarity_scores[0]