
import os
from groq import Groq
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Groq client
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file")

client = Groq(api_key=api_key)


# Generate answer using document context and chat history
def generate_answer(question, retrieved_chunks, chat_history=None):

    # Combine retrieved chunks into context
    context = "\n\n".join(retrieved_chunks)

    # Handle previous conversation
    conversation = ""

    if chat_history:

        for message in chat_history[-6:]:

            role = message["role"].upper()

            content = message["content"]

            conversation += f"{role}: {content}\n\n"

    # Create prompt
    prompt = f"""
You are IntelliAssist-AI, an intelligent document
question-answering assistant.

Use the document context to answer the user's question.

PREVIOUS CONVERSATION:
{conversation}

DOCUMENT CONTEXT:
{context}

CURRENT USER QUESTION:
{question}

INSTRUCTIONS:
1. Give clear and accurate answers.
2. Use the previous conversation to understand follow-up questions.
3. Answer using ONLY information from the document context.
4. If the answer is not available in the document,
   clearly mention that the document does not contain enough information.
5. Use simple language.
6. Do not make up information.
7. Use bullet points wherever appropriate.

ANSWER:
"""

    # Generate response using Groq
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": "You are a helpful document question-answering assistant."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2,
        max_tokens=1000
    )

    # Extract generated answer
    answer = response.choices[0].message.content.strip()

    return answer
