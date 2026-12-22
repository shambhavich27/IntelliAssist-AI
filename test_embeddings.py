
from src.embedding_generator import (
    load_embedding_model,
    generate_embeddings
)

# Sample text chunks
chunks = [
    "Machine learning is a branch of artificial intelligence.",
    "Python is a popular programming language.",
    "Deep learning uses neural networks."
]

# Step 1: Load the model
model = load_embedding_model()

# Step 2: Generate embeddings
embeddings = generate_embeddings(chunks, model)

# Step 3: Display results
print("EMBEDDING GENERATION SUCCESSFUL")

print("Number of chunks:", len(chunks))

print("Embedding shape:", embeddings.shape)

print("First embedding:")
print(embeddings[0])
