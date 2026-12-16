from datetime import datetime

from matcher.data_gen import generate_dataset, save_dataset


def test_reproducible():
    run1 = generate_dataset(seed=42)
    run2 = generate_dataset(seed=42)
    assert run1 == run2


def test_byte_identical(tmp_path):
    save_dataset(generate_dataset(42), tmp_path / "a")
    save_dataset(generate_dataset(42), tmp_path / "b")
    for name in ["candidates", "jobs", "applications"]:
        assert (tmp_path / "a" / f"{name}.jsonl").read_bytes() == \
               (tmp_path / "b" / f"{name}.jsonl").read_bytes()


def test_counts():
    d = generate_dataset(42)
    assert [len(d[k]) for k in ["candidates", "jobs", "applications"]] == [300, 60, 1200]


def test_valid_applications():
    d = generate_dataset(42)
    created = {j["job_id"]: datetime.fromisoformat(j["created_at"]) for j in d["jobs"]}
    for a in d["applications"]:
        assert a["shortlisted"] in (0, 1)
        assert datetime.fromisoformat(a["applied_at"]) >= created[a["job_id"]]


def test_messy_and_sparse():
    d = generate_dataset(42)
    skills = {s for c in d["candidates"] for s in c["raw_skills"]}
    assert {"Python", "python ", "Node.js", "NodeJS"} <= skills
    assert any(not c["raw_skills"] for c in d["candidates"])
