
import faiss
import numpy as np


# Create a FAISS vector index
def create_vector_store(embeddings):

    # Get the number of dimensions
    dimension = embeddings.shape[1]

    # Create an index using inner product
    index = faiss.IndexFlatIP(dimension)

    # Convert embeddings into float32
    embeddings = np.asarray(
        embeddings,
        dtype=np.float32
    )

    # Add embeddings to the index
    index.add(embeddings)

    return index


# Search for similar vectors
def search_similar_chunks(index, query_embedding, top_k=3):

    query_embedding = np.asarray(
        query_embedding,
        dtype=np.float32
    )

    query_embedding = query_embedding.reshape(1, -1)

    scores, indices = index.search(query_embedding, top_k)

    return scores, indices
