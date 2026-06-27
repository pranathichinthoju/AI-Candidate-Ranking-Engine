import faiss
import pickle
import numpy as np

from jd_parser import extract_jd_text
from embeddings import generate_embedding
from data_loader import load_candidates
from ranking import calculate_final_score
from explainability import generate_explanation

print("Loading candidates...")
candidates = load_candidates(
    "data/candidates.jsonl"
)[:1000]

print("Loading FAISS index...")
index = faiss.read_index(
    "models/faiss_index.bin"
)

print("Loading candidate IDs...")
with open(
    "models/candidate_ids.pkl",
    "rb"
) as f:
    candidate_ids = pickle.load(f)

print("Reading JD...")
jd_text = extract_jd_text(
    "data/job_description.txt"
)

print("Generating JD embedding...")
jd_embedding = generate_embedding(
    jd_text
)

D, I = index.search(
    np.array([jd_embedding]).astype("float32"),
    100
)

results = []

for idx, distance in zip(
    I[0],
    D[0]
):

    candidate = candidates[idx]

    semantic_score = (
        1 / (1 + distance)
    )

    scores = calculate_final_score(
        semantic_score,
        candidate
    )

    explanation = generate_explanation(
        candidate,
        scores
    )

    results.append(
        explanation
    )

results = sorted(
    results,
    key=lambda x:
    x["final_score"],
    reverse=True
)

print("\nTOP 10 CANDIDATES\n")

for rank, candidate in enumerate(
    results[:10],
    start=1
):
    print(
        rank,
        candidate["candidate_id"],
        round(
            candidate["final_score"],
            4
        )
    )