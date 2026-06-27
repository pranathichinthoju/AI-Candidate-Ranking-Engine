import json

from candidate_processor import build_candidate_text
from embeddings import generate_embedding

with open(
    "data/candidates.jsonl",
    "r",
    encoding="utf-8"
) as file:

    candidate = json.loads(next(file))

candidate_text = build_candidate_text(candidate)

embedding = generate_embedding(candidate_text)

print("Embedding Length:", len(embedding))

print("\nFirst 10 Values:")

print(embedding[:10])