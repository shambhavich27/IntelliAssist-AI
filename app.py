
import streamlit as st
import tempfile
from pathlib import Path

from src.document_processor import extract_text
from src.text_chunker import split_text

from src.embedding_generator import (
    load_embedding_model,
    generate_embeddings
)

from src.vector_store import (
    create_vector_store,
    search_similar_chunks
)

from src.llm_generator import generate_answer


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="IntelliAssist-AI",
    page_icon="🤖",
    layout="wide"
)


# ==========================================
# SESSION STATE INITIALIZATION
# ==========================================

if "document_processed" not in st.session_state:
    st.session_state.document_processed = False

if "chunks" not in st.session_state:
    st.session_state.chunks = []

if "index" not in st.session_state:
    st.session_state.index = None

if "model" not in st.session_state:
    st.session_state.model = None

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "document_name" not in st.session_state:
    st.session_state.document_name = None


# ==========================================
# APPLICATION TITLE
# ==========================================

st.title("🤖 IntelliAssist-AI")

st.write(
    "Your intelligent document question-answering assistant."
)


# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("IntelliAssist-AI")

st.sidebar.write(
    "Upload documents and ask questions."
)

if st.session_state.document_processed:

    st.sidebar.success("Document ready")

    st.sidebar.write(
        f"📄 {st.session_state.document_name}"
    )

    st.sidebar.write(
        f"Total chunks: {len(st.session_state.chunks)}"
    )

    if st.sidebar.button("Clear Chat History"):

        st.session_state.chat_history = []

        st.rerun()


# ==========================================
# DOCUMENT UPLOAD SECTION
# ==========================================

st.header("Upload Your Document")

uploaded_file = st.file_uploader(
    "Choose a document",
    type=["pdf"]
)


# ==========================================
# DOCUMENT PROCESSING
# ==========================================

if uploaded_file is not None:

    st.success("Document uploaded successfully!")

    st.write("File name:", uploaded_file.name)

    st.write("File size:", uploaded_file.size, "bytes")

    if st.button("Process Document"):

        temp_path = None

        try:

            # Reset previous document data
            st.session_state.document_processed = False
            st.session_state.chunks = []
            st.session_state.index = None
            st.session_state.model = None
            st.session_state.chat_history = []

            # Create temporary file
            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=".pdf"
            ) as temp_file:

                temp_file.write(
                    uploaded_file.getbuffer()
                )

                temp_path = temp_file.name


            # STEP 1: Extract text

            with st.spinner("Extracting document text..."):

                extracted_text = extract_text(temp_path)

            st.success("Text extracted successfully!")


            # STEP 2: Split text into chunks

            with st.spinner("Splitting document into chunks..."):

                chunks = split_text(
                    extracted_text,
                    chunk_size=1000,
                    chunk_overlap=200
                )

            if not chunks:

                raise ValueError(
                    "No text chunks were generated."
                )


            # STEP 3: Load embedding model

            with st.spinner("Loading embedding model..."):

                model = load_embedding_model()


            # STEP 4: Generate embeddings

            with st.spinner("Generating embeddings..."):

                embeddings = generate_embeddings(
                    chunks,
                    model
                )

            st.success("Embeddings generated successfully!")


            # STEP 5: Create FAISS vector store

            with st.spinner("Creating vector database..."):

                index = create_vector_store(embeddings)


            # STEP 6: Save everything in session state

            st.session_state.chunks = chunks

            st.session_state.model = model

            st.session_state.index = index

            st.session_state.document_name = uploaded_file.name

            st.session_state.document_processed = True


            st.success("Document processed successfully!")

            st.write("Total chunks:", len(chunks))

            st.write("Total embeddings:", len(embeddings))

            st.write(
                "Embedding dimensions:",
                embeddings.shape[1]
            )

            st.write(
                "Total vectors stored:",
                index.ntotal
            )

            st.success(
                "Your document is ready for questions!"
            )


        except Exception as e:

            st.error(f"Error processing document: {e}")

        finally:

            if temp_path and Path(temp_path).exists():

                Path(temp_path).unlink(missing_ok=True)


# ==========================================
# PROCESSED DOCUMENT INFORMATION
# ==========================================

if st.session_state.document_processed:

    st.divider()

    st.subheader("📄 Processed Document")

    st.write(
        f"Currently active document: "
        f"**{st.session_state.document_name}**"
    )

    with st.expander("View document chunks"):

        for i, chunk in enumerate(st.session_state.chunks):

            with st.expander(f"Chunk {i + 1}"):

                st.write(chunk)


# ==========================================
# CHAT SECTION
# ==========================================

if st.session_state.document_processed:

    st.divider()

    st.header("💬 Ask Questions About Your Document")

    st.write(
        "Ask multiple questions and continue the conversation "
        "without processing your document again."
    )


    # ======================================
    # DISPLAY PREVIOUS CHAT MESSAGES
    # ======================================

    for message in st.session_state.chat_history:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

            if message["role"] == "assistant":

                if message.get("sources"):

                    with st.expander("View retrieved document context"):

                        for i, chunk in enumerate(message["sources"]):

                            st.write(f"**Source {i + 1}**")

                            st.write(chunk)


    # ======================================
    # USER QUESTION INPUT
    # ======================================

    question = st.chat_input(
        "Ask anything about your document..."
    )


    if question:

        # Save previous conversation
        previous_history = st.session_state.chat_history.copy()

        # Save current user question
        st.session_state.chat_history.append({

            "role": "user",

            "content": question

        })


        with st.chat_message("user"):

            st.markdown(question)


        # ==================================
        # CONTEXT-AWARE QUESTION RETRIEVAL
        # ==================================

        with st.chat_message("assistant"):

            try:

                with st.spinner(
                    "Searching document and generating answer..."
                ):

                    # Get previous user questions
                    previous_questions = [

                        msg["content"]

                        for msg in previous_history

                        if msg["role"] == "user"

                    ]


                    # Combine previous question with current question
                    search_query = question

                    if previous_questions:

                        search_query = (
                            previous_questions[-1]
                            + " "
                            + question
                        )


                    # Generate query embedding
                    query_embedding = generate_embeddings(
                        [search_query],
                        st.session_state.model
                    )


                    # Search FAISS vector database
                    scores, indices = search_similar_chunks(
                        st.session_state.index,
                        query_embedding,
                        top_k=3
                    )


                    # Collect relevant chunks
                    retrieved_chunks = [

                        st.session_state.chunks[i]

                        for i in indices[0]

                        if i != -1

                    ]


                    # Generate answer using Groq
                    if retrieved_chunks:

                        answer = generate_answer(
                            question,
                            retrieved_chunks,
                            previous_history
                        )

                    else:

                        answer = (
                            "I couldn't find relevant information "
                            "in the uploaded document."
                        )


                # Display AI answer
                st.markdown(answer)


                # Save answer in chat history
                st.session_state.chat_history.append({

                    "role": "assistant",

                    "content": answer,

                    "sources": retrieved_chunks

                })


                # Display retrieved context
                if retrieved_chunks:

                    with st.expander(
                        "View retrieved document context"
                    ):

                        for i, chunk in enumerate(retrieved_chunks):

                            st.write(f"**Source {i + 1}**")

                            st.write(chunk)


            except Exception as e:

                error_message = f"Error generating answer: {e}"

                st.error(error_message)

                st.session_state.chat_history.append({

                    "role": "assistant",

                    "content": error_message,

                    "sources": []

                })


else:

    st.info(
        "Please upload and process a PDF document "
        "before asking questions."
    )
