import numpy as np
import pickle

from data_loader import load_candidates
from candidate_processor import build_candidate_text
from embeddings import generate_embedding

print("Loading candidates...")

candidates = load_candidates(
    "data/candidates.jsonl"
)

embeddings = []
candidate_ids = []

total = len(candidates)

for i, candidate in enumerate(candidates):

    text = build_candidate_text(candidate)

    embedding = generate_embedding(text)

    embeddings.append(embedding)

    candidate_ids.append(
        candidate["candidate_id"]
    )
if i % 1000 == 0:
    print(f"Processed {i}/{len(candidates)} candidates")
embeddings = np.array(
    embeddings,
    dtype="float32"
)

np.save(
    "models/candidate_embeddings.npy",
    embeddings
)

with open(
    "models/candidate_ids.pkl",
    "wb"
) as f:
    pickle.dump(candidate_ids, f)

print("\nDONE!")
print("Total Candidates:", len(candidate_ids))
print("Embedding Shape:", embeddings.shape)