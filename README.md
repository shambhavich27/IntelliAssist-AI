# 🤖 IntelliAssist-AI

An AI-powered document question-answering assistant built using **Retrieval-Augmented Generation (RAG)**.

IntelliAssist-AI allows users to upload PDF documents and ask questions about their content. It retrieves relevant information from the uploaded document and uses an LLM to generate clear, context-based answers.

## ✨ Features

- **PDF Upload:** Upload PDF documents for analysis.
- **Text Extraction:** Extract text from uploaded documents using PyMuPDF.
- **Text Chunking:** Split extracted text into smaller overlapping chunks.
- **Semantic Search:** Generate embeddings using Sentence Transformers.
- **Vector Search:** Store and retrieve relevant chunks using FAISS.
- **AI-Powered Answers:** Generate answers using the Groq API.
- **Conversational Context:** Maintain chat history to support follow-up questions.
- **Source Context:** View the retrieved document chunks used to generate answers.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | User interface |
| PyMuPDF | PDF text extraction |
| Sentence Transformers | Text embeddings |
| FAISS | Vector similarity search |
| Groq API | LLM-based answer generation |

## 📁 Project Structure

```text
IntelliAssist-AI/
│
├── app.py
├── requirements.txt
│
├── src/
│   ├── __init__.py
│   ├── document_processor.py
│   ├── text_chunker.py
│   ├── embedding_generator.py
│   ├── vector_store.py
│   └── llm_generator.py
│
├── test_embeddings.py
├── test_llm_generator.py
├── test_processor.py
└── test_vector_store.py
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/shambhavich27/IntelliAssist-AI.git
```

### 2. Navigate to the project directory

```bash
cd IntelliAssist-AI
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**macOS/Linux**
```bash
source .venv/bin/activate
```

**Windows**
```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the Groq API key

Create a `.env` file in the root directory:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace `your_groq_api_key` with your own Groq API key.

**Important:** Never upload your `.env` file or share your API key publicly.

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🔄 How It Works

1. The user uploads a PDF document.
2. Text is extracted from the document.
3. Extracted text is divided into smaller overlapping chunks.
4. Sentence Transformers converts the chunks into numerical embeddings.
5. FAISS stores the embeddings and performs similarity searches.
6. Relevant document chunks are retrieved based on the user's question.
7. Groq generates an answer using the retrieved context.
8. Chat history helps the assistant understand follow-up questions.

## 🎯 Project Objective

The objective of IntelliAssist-AI is to make information retrieval from lengthy documents easier by combining semantic search with Large Language Models.

Instead of manually searching through pages, users can interact with their documents through natural-language questions.

---

**Developed by:** Shambhavi Chandra

