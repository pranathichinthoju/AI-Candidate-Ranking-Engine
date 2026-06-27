# src/save_candidate_ids.py

from data_loader import load_candidates
import pickle

candidates = load_candidates(
    "data/candidates.jsonl"
)

candidate_ids = [
    c["candidate_id"]
    for c in candidates[:1000]
]

with open(
    "models/candidate_ids.pkl",
    "wb"
) as f:
    pickle.dump(
        candidate_ids,
        f
    )

print("Saved Candidate IDs")