import faiss
import numpy as np

embeddings = np.load("models/candidate_embeddings.npy")

print("Embedding Shape:", embeddings.shape)

dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)

index.add(
    embeddings.astype("float32")
)

faiss.write_index(
    index,
    "models/faiss_index.bin"
)

print("FAISS Index Created!")
print("Total Vectors:", index.ntotal)