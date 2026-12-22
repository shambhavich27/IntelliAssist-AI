
import streamlit as st
from sentence_transformers import SentenceTransformer


# Load the pre-trained embedding model
@st.cache_resource
def load_embedding_model():

    model = SentenceTransformer("all-MiniLM-L6-v2")

    return model


# Generate embeddings for text chunks
def generate_embeddings(chunks, model):

    embeddings = model.encode(
        chunks,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    return embeddings
