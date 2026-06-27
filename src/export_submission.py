import faiss
import pickle
import numpy as np
import pandas as pd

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

for idx, distance in zip(I[0], D[0]):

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

    results.append({
        "candidate_id":
            candidate["candidate_id"],

        "score":
            round(
                scores["final_score"],
                4
            ),

        "reasoning":
            "; ".join(
                explanation["reasons"]
            )
    })

results = sorted(
    results,
    key=lambda x: x["score"],
    reverse=True
)

for i, row in enumerate(results):
    row["rank"] = i + 1

submission = pd.DataFrame(
    results
)[
    [
        "candidate_id",
        "rank",
        "score",
        "reasoning"
    ]
]

submission.to_csv(
    "outputs/submission.csv",
    index=False
)

print("\nSubmission saved!")
print(submission.head())