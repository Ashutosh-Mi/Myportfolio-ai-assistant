import faiss
import numpy as np

from sentence_transformers import SentenceTransformer


# LOAD EMBEDDING MODEL
model = SentenceTransformer('all-MiniLM-L6-v2')


# CREATE VECTOR DATABASE
dimension = 384

index = faiss.IndexFlatL2(dimension)

# STORE TEXT CHUNKS
stored_chunks = []


# CONVERT TEXT → VECTOR
def embed_text(text):
    return model.encode(text)


# ADD CHUNKS TO DATABASE
def add_chunks(chunks):
    global stored_chunks

    vectors = []

    for chunk in chunks:
        vector = embed_text(chunk)

        vectors.append(vector)
        stored_chunks.append(chunk)

    vectors = np.array(vectors).astype("float32")

    index.add(vectors)


# SEARCH RELEVANT CHUNKS
def search(query, k=3):

    query_vector = np.array(
        [embed_text(query)]
    ).astype("float32")

    distances, indices = index.search(query_vector, k)

    results = []

    for i in indices[0]:
        results.append(stored_chunks[i])

    return results