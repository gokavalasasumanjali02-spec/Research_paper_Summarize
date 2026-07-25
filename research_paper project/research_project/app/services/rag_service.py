import faiss
import numpy as np

stored_chunks = []
index = None


def save_chunks(chunks):
    global stored_chunks
    stored_chunks = chunks


def build_index(embeddings):
    global index

    dim = len(embeddings[0])

    index = faiss.IndexFlatL2(dim)

    index.add(
        np.array(embeddings).astype("float32")
    )


def retrieve(query_embedding, k=5):
    global index, stored_chunks

    if index is None:
        return []

    D, I = index.search(
        np.array([query_embedding]).astype("float32"),
        k
    )

    return [
        stored_chunks[i]
        for i in I[0]
        if i < len(stored_chunks)
    ]