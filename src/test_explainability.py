from data_loader import load_candidates

from ranking import (
    calculate_final_score
)

from explainability import (
    generate_explanation
)

candidates = load_candidates(
    "data/candidates.jsonl"
)

candidate = candidates[0]

scores = calculate_final_score(
    semantic_score=0.85,
    candidate=candidate
)

result = generate_explanation(
    candidate,
    scores
)

print(result)