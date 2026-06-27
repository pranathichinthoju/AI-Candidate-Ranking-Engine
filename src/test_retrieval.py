import faiss
import numpy as np

index = faiss.read_index(
    "models/faiss_index.bin"
)

query = np.load(
    "models/candidate_embeddings.npy"
)[0].reshape(1, -1)

distances, indices = index.search(
    query.astype("float32"),
    5
)

print("Top Matches:")
print(indices)