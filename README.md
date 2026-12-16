# Resume Matcher AI

Week 1: project bootstrap and a reproducible synthetic dataset. Runs on a laptop CPU, no API keys. Python 3.10-3.13.

## Setup (3 steps)

1. Create and activate a virtual environment
   - Windows: `python -m venv venv` then `venv\Scripts\activate`
   - Mac/Linux: `python3 -m venv venv` then `source venv/bin/activate`
2. Install dependencies: `pip install -r requirements.txt`
3. Generate data and run tests: `python src/matcher/data_gen.py` then `pytest -v`

## Sample output

| File | Rows |
|---|---|
| `data/synthetic/candidates.jsonl` | 300 |
| `data/synthetic/jobs.jsonl` | 60 |
| `data/synthetic/applications.jsonl` | 1,200 |

## Data notes

- Fixed seed (42) and fixed start date, so repeated runs are byte-identical on the same Python version
- Messy skill strings: mixed casing, trailing spaces, aliases
- About 30% fresh-grad profiles, some with no skills
- Applications are always dated after the job was posted
- `shortlisted` probability depends on required-skill overlap and experience
