<h1 align="center">YouTube RAG Chatbot</h1>

<p align="center">
  An AI-powered Retrieval-Augmented Generation (RAG) chatbot for YouTube videos, built with FastAPI, LangChain, ChromaDB, and Gemini.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12-blue?logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/FastAPI-0.116-009688?logo=fastapi&logoColor=white">
  <img src="https://img.shields.io/badge/LangChain-black?logo=langchain&logoColor=white">
  <img src="https://img.shields.io/badge/ChromaDB-VectorDB-orange">
  <img src="https://img.shields.io/badge/Gemini-AI-4285F4?logo=googlegemini&logoColor=white">
  <img src="https://img.shields.io/badge/License-MIT-lightgrey">
</p>

<p align="center">
  <img src="assets/image.png" alt="Banner" width="100%">
</p>

---

## 📖 Overview

This project is an AI-powered YouTube question-answering application built on Retrieval-Augmented Generation (RAG).

Users paste a YouTube URL, and the app automatically pulls the transcript, splits it into semantic chunks, embeds each chunk, stores the vectors in ChromaDB, retrieves the most relevant context for a given question using hybrid search, and generates an accurate, grounded answer using Google's Gemini model.

The app also includes secure authentication, protected routes, and persistent chat history, wrapped in a simple FastAPI + Jinja2 web interface.

---


## ✨ Features

**Authentication & security**
- 🔐 Secure user authentication
- 🔒 Protected routes
- 👤 User registration
- 🔑 Password hashing

**Ingestion pipeline**
- 📺 YouTube transcript extraction
- ✂️ Timestamp-based chunking
- 🧠 HuggingFace embeddings
- 📦 ChromaDB vector storage

**Retrieval & generation**
- 🔍 Hybrid retrieval (semantic + keyword)
- 🤖 Gemini-powered responses grounded in retrieved context
- 💬 Persistent chat history per user

**App**
- ⚡ FastAPI backend
- 🎨 Jinja2 server-rendered frontend

---

## 🏗️ Architecture

```
YouTube URL → Transcript → Chunking → Embeddings → ChromaDB
                                                        │
                                        User query ─────┼─────▶ Semantic search
                                                        │            +
                                                        │        BM25 search
                                                        │            │
                                                        │      Merge + re-rank
                                                        │            │
                                                        └──▶ Gemini (context + query)
                                                                     │
                                                                  Answer
```

## 🔄 Workflow

1. User submits a YouTube URL.
2. The application extracts the video transcript.
3. The transcript is split into timestamp-based chunks.
4. HuggingFace embeddings convert each chunk into vectors.
5. ChromaDB stores the vectors.
6. When a user asks a question:
   - **Semantic search** retrieves the most similar chunks by meaning.
   - **BM25** retrieves chunks by keyword overlap.
   - Both result sets are combined via **hybrid retrieval** and re-ranked.
7. The top-ranked context is passed to Gemini along with the user's query.
8. Gemini generates an answer grounded only in the retrieved context.
9. The response is displayed and saved to the user's chat history.

---

## 🧱 Tech stack

| Layer | Technology |
|---|---|
| Backend | FastAPI |
| Orchestration | LangChain |
| Vector store | ChromaDB |
| Embeddings | HuggingFace |
| LLM | Google Gemini |
| Retrieval | Semantic search + BM25 (hybrid) |
| Frontend | Jinja2 templates |
| Auth | Password hashing, session-protected routes |

---

## 🚀 Getting started

### Prerequisites
- Python 3.12+
- A Gemini API key

### Installation

```bash
# Clone the repository
https://github.com/SouravDasz/youtube-rag-chatbot.git
cd youtube-rag-chatbot

# Create and activate a virtual environment
python -m venv venv
source venv/bin/activate   # on Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the app
uvicorn app.main:app --reload
```

The app will be available at `http://localhost:8000`.

---

## 🔑 Environment variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
SECRET_KEY=your_session_secret
ALGORITHM=algorithm for jwt token
ACCESS_TOKEN_EXPIRE_MINUTES=60
```

---

## 📁 Project structure

```
youtube-rag-chatbot/
├── app/                  # Core application logic (routes, RAG pipeline, auth)
├── assets/               # Images used in README / docs
│   └── image.png
├── static/               # Frontend static files
│   ├── css/
│   └── js/
├── templates/            # Jinja2 HTML templates
├── venv/                 # Virtual environment (not committed)
├── .env                  # Environment variables (not committed)
├── .gitignore
├── main.py               # FastAPI entrypoint
├── requirements.txt
└── README.md
```

---

## 🗺️ Roadmap

- [ ] Streaming responses
- [ ] Multi-video / playlist support
- [ ] Source timestamp citations in answers
- [ ] Dockerfile + docker-compose setup

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).
