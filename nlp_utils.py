import re

import nltk
from PyPDF2 import PdfReader


SKILLS_DB = {
    "python",
    "flask",
    "django",
    "sql",
    "mysql",
    "postgresql",
    "mongodb",
    "aws",
    "azure",
    "docker",
    "kubernetes",
    "git",
    "linux",
    "html",
    "css",
    "javascript",
    "react",
    "node",
    "nlp",
    "machine learning",
    "data analysis",
    "pandas",
    "numpy",
    "scikit-learn",
    "tensorflow",
    "pytorch",
    "rest api",
    "communication",
    "problem solving",
    "agile",
}


def _ensure_nltk_data() -> None:
    try:
        nltk.data.find("tokenizers/punkt")
    except LookupError:
        nltk.download("punkt", quiet=True)


def extract_text_from_pdf(pdf_path: Path) -> str:
    extracted = []
    reader = PdfReader(str(pdf_path))
    for page in reader.pages:
        extracted.append(page.extract_text() or "")
    return "\n".join(extracted)


def normalize_text(text: str) -> str:
    return re.sub(r"\s+", " ", text.strip().lower())


def tokenize_text(text: str) -> list[str]:
    _ensure_nltk_data()
    cleaned = re.sub(r"[^a-zA-Z0-9+#.\s]", " ", text.lower())
    return nltk.word_tokenize(cleaned)


def extract_skills(text: str) -> set[str]:
    normalized = normalize_text(text)
    tokens = set(tokenize_text(text))
    found_skills = set()

    for skill in SKILLS_DB:
        if " " in skill:
            if skill in normalized:
                found_skills.add(skill)
        elif skill in tokens:
            found_skills.add(skill)

    return found_skills


def _keywords(text: str) -> set[str]:
    tokens = tokenize_text(text)
    return {token for token in tokens if len(token) > 2}


def analyze_resume_against_job(resume_text: str, job_description_text: str) -> dict:
    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description_text)

    missing_skills = sorted(job_skills - resume_skills)
    matching_skills = sorted(job_skills & resume_skills)

    if job_skills:
        match_percentage = round((len(matching_skills) / len(job_skills)) * 100, 2)
    else:
        match_percentage = 0.0

    resume_keywords = _keywords(resume_text)
    job_keywords = _keywords(job_description_text)
    missing_keywords = sorted(list(job_keywords - resume_keywords))[:15]

    suggestions = []
    if missing_skills:
        suggestions.append(
            "Add project or work examples that demonstrate these missing skills: "
            + ", ".join(missing_skills[:8])
            + "."
        )
    if match_percentage < 60:
        suggestions.append(
            "Tailor your summary section to align with the role's core requirements."
        )
    if missing_keywords:
        suggestions.append(
            "Incorporate important keywords naturally in your experience bullets: "
            + ", ".join(missing_keywords[:8])
            + "."
        )
    if not suggestions:
        suggestions.append("Great alignment. Keep measurable achievements to strengthen impact.")

    return {
        "match_percentage": match_percentage,
        "resume_skills": sorted(resume_skills),
        "job_skills": sorted(job_skills),
        "matching_skills": matching_skills,
        "missing_skills": missing_skills,
        "suggestions": suggestions,
        "missing_keywords": missing_keywords,
    }
