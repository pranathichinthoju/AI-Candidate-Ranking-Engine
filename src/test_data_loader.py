from data_loader import load_candidates

candidates = load_candidates(
    "data/candidates.jsonl"
)

print(
    "Total Candidates:",
    len(candidates)
)

print(
    "First Candidate ID:",
    candidates[0]["candidate_id"]
)