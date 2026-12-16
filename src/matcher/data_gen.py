"""Seeded synthetic data generator for the resume matcher project."""
import json
import random
from datetime import datetime, timedelta
from pathlib import Path

START = datetime(2026, 1, 1)  # fixed date: never use datetime.now()
DAYS = 181  # about 6 months

SKILLS = {
    "Python": ["Python", "python ", "PYTHON", "python3"],
    "Node.js": ["Node.js", "NodeJS", "node js", "node"],
    "SQL": ["SQL", "sql", " Sql"],
    "JavaScript": ["JavaScript", "javascript", "JS"],
    "Machine Learning": ["Machine Learning", "ML", "machine-learning"],
    "React": ["React", "ReactJS", "react.js"],
    "Docker": ["Docker", "docker "],
    "FastAPI": ["FastAPI", "fast api", "fastapi"],
    "scikit-learn": ["scikit-learn", "sklearn", "Scikit Learn"],
    "Git": ["Git", "git", "GIT "],
}
NAMES = list(SKILLS)
CITIES = ["Chennai", "Bengaluru", "Hyderabad", "Madurai", "Coimbatore", "Pune"]
TITLES = ["ML Engineer", "Data Analyst", "Backend Developer",
          "Full Stack Developer", "AI Engineer", "Data Engineer"]


def _timestamp(rng, start, end):
    seconds = int((end - start).total_seconds())
    return start + timedelta(seconds=rng.randint(0, seconds))


def generate_dataset(seed=42):
    rng = random.Random(seed)
    end = START + timedelta(days=DAYS)

    candidates, true_skills = [], {}
    for i in range(1, 301):
        fresher = rng.random() < 0.3
        years = 0.0 if fresher else round(rng.uniform(0.5, 12), 1)
        skills = rng.sample(NAMES, rng.randint(0, 2) if fresher else rng.randint(3, 7))
        raw = [rng.choice(SKILLS[s]) for s in skills]
        cid = f"C{i:04d}"
        true_skills[cid] = set(skills)
        if not raw:
            text = "Fresh graduate looking for a first opportunity."
        elif fresher:
            text = f"Fresh graduate with coursework in {', '.join(raw)}."
        else:
            text = f"Professional with {years} years of experience in {', '.join(raw)}."
        candidates.append({"candidate_id": cid, "city": rng.choice(CITIES),
                           "years_exp": years, "raw_skills": raw, "resume_text": text})

    jobs, created = [], {}
    for i in range(1, 61):
        picked = rng.sample(NAMES, rng.randint(4, 7))
        split = rng.randint(2, 3)
        jid = f"J{i:03d}"
        ts = _timestamp(rng, START, end - timedelta(days=14))
        created[jid] = ts
        jobs.append({"job_id": jid, "title": rng.choice(TITLES),
                     "required_skills": picked[:split],
                     "preferred_skills": picked[split:],
                     "created_at": ts.isoformat()})

    applications, seen = [], set()
    while len(applications) < 1200:
        c, j = rng.choice(candidates), rng.choice(jobs)
        key = (c["candidate_id"], j["job_id"])
        if key in seen:
            continue
        seen.add(key)
        required = set(j["required_skills"])
        overlap = len(required & true_skills[key[0]]) / len(required)
        chance = 0.05 + 0.65 * overlap + 0.01 * min(c["years_exp"], 10)
        applications.append({
            "candidate_id": key[0], "job_id": key[1],
            "applied_at": _timestamp(rng, created[key[1]], end).isoformat(),
            "shortlisted": int(rng.random() < chance),
        })

    return {"candidates": candidates, "jobs": jobs, "applications": applications}


def save_dataset(data, out_dir):
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    for name, rows in data.items():
        with open(out_dir / f"{name}.jsonl", "w", encoding="utf-8", newline="\n") as f:
            for row in rows:
                f.write(json.dumps(row, sort_keys=True) + "\n")


if __name__ == "__main__":
    dataset = generate_dataset(seed=42)
    target = Path(__file__).resolve().parents[2] / "data" / "synthetic"
    save_dataset(dataset, target)
    for name, rows in dataset.items():
        print(f"{name}: {len(rows)}")
    print(f"Saved to {target}")
