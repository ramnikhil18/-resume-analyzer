"""Compare a resume and a job description using a small skill vocabulary."""
import argparse
import re
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer

SKILLS = ["Python", "SQL", "Excel", "Power BI", "Tableau", "Java", "JavaScript",
          "ServiceNow", "ITIL", "VPN", "Outlook", "Citrix", "Active Directory",
          "Incident Management", "Windows", "Linux", "Azure", "AWS", "Git",
          "Machine Learning", "RAG", "Pandas", "C++", "C#", "Docker"]


def skills(text):
    clean = " ".join(text.split())
    return {s for s in SKILLS if re.search(r"(?<!\w)" + re.escape(s) + r"(?!\w)", clean, re.I)}


def compare(resume, job):
    required = skills(job)
    found = skills(resume)
    try:
        vectors = TfidfVectorizer(stop_words="english").fit_transform([resume, job])
        similarity = float((vectors[0] @ vectors[1].T).toarray()[0, 0])
    except ValueError:
        similarity = 0.0
    return sorted(required & found), sorted(required - found), similarity


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("resume", nargs="?", default="resume.txt")
    parser.add_argument("job", nargs="?", default="job.txt")
    args = parser.parse_args()
    texts = [Path(p).read_text(encoding="utf-8-sig") for p in (args.resume, args.job)]
    if not all(t.strip() for t in texts):
        raise SystemExit("Both files need text.")
    matched, missing, score = compare(*texts)
    print("Job terms in resume:", ", ".join(matched) or "None")
    print("Job terms to review:", ", ".join(missing) or "None")
    print(f"Text similarity: {score:.2f} out of 1.00 (word overlap only)")
