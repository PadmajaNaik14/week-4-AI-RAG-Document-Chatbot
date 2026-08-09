# 📄 RAG Document Chatbot (Week 4 Assignment)

A Retrieval-Augmented Generation (RAG) based document chatbot that allows users to upload PDF documents and ask questions about their content.

The application extracts text from uploaded PDFs, splits the content into manageable chunks, generates vector embeddings, stores them in ChromaDB, and retrieves relevant information to generate answers using Google Gemini.

---

## 📌 Project Overview

The RAG Document Chatbot combines document retrieval with Large Language Models (LLMs) to provide answers based on the content of uploaded PDF documents.

Instead of sending the entire document to the LLM, the application:

1. Extracts text from PDF documents.
2. Splits the text into smaller chunks.
3. Converts the chunks into vector embeddings.
4. Stores the embeddings in ChromaDB.
5. Retrieves the most relevant chunks for a user's question.
6. Sends the retrieved context to Gemini.
7. Generates an answer based on the document content.

The application also supports conversational follow-up questions using chat history.

---

## ✨ Features

### Core Features

- 📄 Upload one or more PDF documents
- 🔍 Extract text from PDFs
- ✂️ Split documents into smaller chunks
- 🧠 Generate vector embeddings
- 🗄️ Store embeddings using ChromaDB
- 🔎 Perform semantic similarity search
- 🤖 Generate answers using Google Gemini
- 💬 Interactive conversational chatbot
- 🔄 Follow-up questions using conversation history
- 🧹 Clear the vector database
- ♻️ Automatically rebuild the knowledge base when documents change
- ⚠️ Error handling for invalid or empty documents
- 🌐 Simple and clean Streamlit interface

---

## 🏗️ Architecture

```text
                     ┌──────────────────┐
                     │      User        │
                     └────────┬─────────┘
                              │
                              ▼
                     ┌──────────────────┐
                     │  Streamlit UI    │
                     └────────┬─────────┘
                              │
                    Upload PDF Documents
                              │
                              ▼
                     ┌──────────────────┐
                     │   PDF Loader     │
                     │     PyPDF        │
                     └────────┬─────────┘
                              │
                              ▼
                     ┌──────────────────┐
                     │ Text Splitter    │
                     │  Chunking        │
                     └────────┬─────────┘
                              │
                              ▼
                     ┌──────────────────┐
                     │   Embeddings     │
                     │  Gemini Model    │
                     └────────┬─────────┘
                              │
                              ▼
                     ┌──────────────────┐
                     │    ChromaDB      │
                     │ Vector Database  │
                     └────────┬─────────┘
                              │
                       User Question
                              │
                              ▼
                     ┌──────────────────┐
                     │ Similarity Search│
                     └────────┬─────────┘
                              │
                       Relevant Chunks
                              │
                              ▼
                     ┌──────────────────┐
                     │  Google Gemini   │
                     │       LLM        │
                     └────────┬─────────┘
                              │
                              ▼
                     ┌──────────────────┐
                     │     Answer       │
                     └──────────────────┘


| Technology    | Purpose                               |
| ------------- | ------------------------------------- |
| Python        | Main programming language             |
| Streamlit     | Web interface                         |
| LangChain     | RAG framework and document processing |
| Google Gemini | LLM and embedding model               |
| ChromaDB      | Vector database                       |
| PyPDF         | PDF text extraction                   |
| python-dotenv | Environment variable management       |


Project Structure
rag-document-chatbot/
│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
├── .env.example
│
├── data/
│   └── uploads/
│
├── chroma_db/
│
└── src/
    ├── pdf_loader.py
    ├── text_splitter.py
    ├── embeddings.py
    ├── vector_store.py
    ├── rag_chatbot.py
    └── utils.py

File Description
app.py

Main Streamlit application.

Handles:

PDF uploads
Automatic document processing
Chat interface
Conversation history
Clearing the knowledge base
pdf_loader.py

Loads PDF files and extracts their text using PyPDF.

text_splitter.py

Splits extracted document text into smaller overlapping chunks.

embeddings.py

Initializes the Google Gemini embedding model.

vector_store.py

Handles:

ChromaDB creation
Vector storage
Similarity search
Database clearing
rag_chatbot.py

Handles:

Document retrieval
Context creation
Prompt construction
Gemini response generation
Conversation context
utils.py

Contains utility and helper functions.

⚙️ Requirements

Make sure you have:

Python 3.10 or newer
pip
A Google Gemini API key

🚀 Installation
1. Clone the repository
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git

Move into the project directory:

cd rag-document-chatbot
2. Create a virtual environment

Windows:

python -m venv .venv

Activate it:

.\.venv\Scripts\Activate.ps1

If PowerShell activation is unavailable, you can use Command Prompt:

.venv\Scripts\activate
3. Install dependencies
pip install -r requirements.txt
🔑 API Key Configuration

Create a .env file in the project root.

GOOGLE_API_KEY=your_gemini_api_key

You can use .env.example as a template.

Important

Do not commit .env to GitHub.

The .gitignore file should contain:

.env
.venv/
__pycache__/
chroma_db/
data/uploads/

Developer
Padmaja G Naik
