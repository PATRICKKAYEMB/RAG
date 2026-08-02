# 🤖 Conversational RAG Engine with FastAPI & LangChain

[![FastAPI](https://img.shields.io/badge/FastAPI-1.0.0-009688?style=flat&logo=fastapi)](https://fastapi.tiangolo.com/)
[![LangChain](https://img.shields.io/badge/LangChain-LCEL-1C3C3C?style=flat)](https://python.langchain.com/)
[![Google Gemini](https://img.shields.io/badge/Google_Gemini-2.5_Flash-4285F4?style=flat)](https://ai.google.dev/)
[![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector_Store-FF6F00)](https://www.trychroma.com/)

> **Author:** Patrick Kayemba  
> **Project Type:** Conversational Retrieval-Augmented Generation (RAG) Backend API  
> **Built With:** FastAPI • LangChain (LCEL) • Google Gemini 2.5 Flash • ChromaDB

---

# 📖 Overview

This project is a backend API implementing the **Retrieval-Augmented Generation (RAG)** architecture using **FastAPI**, **LangChain**, **Google Gemini**, and **ChromaDB**.

It enables users to upload PDF documents, extract and split their content into chunks, generate vector embeddings, store them in a local vector database, and answer questions using only the information retrieved from the indexed documents.

The application is designed to provide accurate, context-aware responses while minimizing hallucinations by grounding every answer in the retrieved document context.

---

# Features

- 📄 Upload PDF documents
- ✂️ Extract and split text into semantic chunks
- 🧠 Generate embeddings using Google Gemini
- 💾 Store embeddings in ChromaDB
- 🔍 Perform semantic similarity search
- 💬 Generate answers using Gemini 2.5 Flash
- ⚡ FastAPI REST API
- 🔗 LangChain Expression Language (LCEL) pipeline

---

# 🏗️ Project Structure

```text
.
├── app/
│   ├── core/
│   │   ├── config.py
│   │   └── __init__.py
│   │
│   ├── service/
│   │   ├── rag_service.py
│   │   └── __init__.py
│   │
│   └── __init__.py
│
├── main.py
├── .env
└── requirements.txt
```

## File Description

| File | Description |
|------|-------------|
| `main.py` | FastAPI application entry point |
| `config.py` | Application configuration and environment variables |
| `rag_service.py` | LangChain LCEL RAG pipeline |
| `.env` | Environment variables |
| `requirements.txt` | Project dependencies |

---

# 🚀 Getting Started

## 1. Clone the repository

```bash
 git clone https://github.com/PATRICKKAYEMB/RAG.git

cd RAG
```

---

## 2. Create a virtual environment

```bash
python -m venv venv
```

---

## 3. Activate the virtual environment

### Linux / macOS

```bash
source venv/bin/activate
```

### Windows

```cmd
venv\Scripts\activate
```

---

## 4. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 5. Configure environment variables

Create a `.env` file in the project root.

```env
GOOGLE_API_KEY=your_google_api_key
```

---

## 6. Run the application

```bash
uvicorn main:app --reload
```

The API will be available at:

```
http://127.0.0.1:8000
```

---

# 📚 API Documentation

FastAPI automatically generates interactive API documentation.

### Swagger UI

```
http://127.0.0.1:8000/docs
```

### ReDoc

```
http://127.0.0.1:8000/redoc
```

---

# ⚙️ Technology Stack

- Python 3.13
- FastAPI
- LangChain (LCEL)
- Google Gemini 2.5 Flash
- Google Gemini Embeddings
- ChromaDB

---

# 🔄 RAG Workflow

The application follows the Retrieval-Augmented Generation (RAG) pipeline:

1. Upload a PDF document.
2. Extract the document text.
3. Split the text into manageable chunks.
4. Generate vector embeddings.
5. Store embeddings in ChromaDB.
6. Retrieve the most relevant chunks based on the user's query.
7. Generate an answer using Gemini 2.5 Flash with the retrieved context.

---

# 📌 Future Improvements

- Support multiple document formats (DOCX, TXT, Markdown)
- Conversation memory
- Document management (update/delete)
- Metadata filtering
- Streaming responses
- Authentication and user management
- Docker deployment
- Unit and integration tests

---