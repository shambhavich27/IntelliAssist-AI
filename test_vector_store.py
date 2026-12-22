
from src.embedding_generator import (
    load_embedding_model,
    generate_embeddings
)

from src.vector_store import (
    create_vector_store,
    search_similar_chunks
)

# Sample document chunks
chunks = [
    "Python is a programming language.",
    "Machine learning is a branch of artificial intelligence.",
    "Neural networks are used in deep learning."
]

# Step 1: Load embedding model
model = load_embedding_model()

# Step 2: Generate embeddings
embeddings = generate_embeddings(chunks, model)

# Step 3: Create FAISS database
index = create_vector_store(embeddings)

print("FAISS DATABASE CREATED SUCCESSFULLY")

# Step 4: Convert query into embedding
query = ["What is artificial intelligence?"]

query_embedding = generate_embeddings(query, model)

# Step 5: Search similar chunks
scores, indices = search_similar_chunks(
    index,
    query_embedding,
    top_k=2
)

# Step 6: Display results
print("\nSEARCH RESULTS")

for i, idx in enumerate(indices[0]):
    print("\nMatched chunk:", chunks[idx])
    print("Similarity score:", scores[0][i])
