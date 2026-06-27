from data_loader import load_candidates
from ranking import calculate_score

candidates = load_candidates(
    "data/candidates.jsonl"
)

candidate = candidates[0]

result = calculate_score(candidate)

print(result)