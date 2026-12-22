
from src.llm_generator import generate_answer

# Sample retrieved document chunks
retrieved_chunks = [
    """
    Artificial Intelligence is a branch of
    computer science that focuses on creating
    machines capable of performing tasks
    that normally require human intelligence.
    """,

    """
    Machine learning is a subset of Artificial
    Intelligence that enables systems to learn
    from data without being explicitly programmed.
    """
]

# Ask a question
question = "What is Artificial Intelligence?"

# Generate answer
answer = generate_answer(
    question,
    retrieved_chunks
)

print("\n========== INTELLIASSIST AI ==========")
print("\nQUESTION:", question)
print("\nGENERATED ANSWER:\n")
print(answer)
print("\n======================================")
