import json
from candidate_processor import build_candidate_text

with open(
    "data/candidates.jsonl",
    "r",
    encoding="utf-8"
) as file:

    candidate = json.loads(next(file))

text = build_candidate_text(candidate)

print(text)