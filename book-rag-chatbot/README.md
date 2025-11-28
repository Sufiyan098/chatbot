# Book RAG Chatbot

This project is a Retrieval-Augmented Generation (RAG) chatbot example to embed into a published book. The system uses:

- FastAPI backend (Python)
- Qdrant Cloud as a vector store (Free Tier)
- Neon Serverless Postgres for metadata
- OpenAI (Agents/ChatKit) SDKs for embeddings and chat completions

Features:
- Ingest book text and chunk into embeddings stored in Qdrant
- Query interface that retrieves relevant context passages and generates answers with LLM
- Selected-text-only mode: user can highlight text in the book and ask a question constrained to that text
- Example Chat widget that can be embedded on a web page (a small JS snippet)

---

## Setup

1) Clone the repo

2) Install dependencies

PowerShell:

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

3) Environment variables

Create a `.env` file under `backend` with:

```
OPENAI_API_KEY=sk-...  
QDRANT_URL=https://<your-instance>.qdrant.cloud
QDRANT_API_KEY=<your-qdrant-api-key>
NEON_DB_URL=postgresql://user:password@<host>:5432/dbname
QDRANT_COLLECTION=books
```

4) Start backend development server

```powershell
uvicorn app.main:app --reload --port 8000
```

5) Ingest sample book (or your own)

```powershell
python scripts\ingest_sample.py
```

6) Open `frontend/chat_widget.html` in a browser (note: for CORS, backend must be running at `http://localhost:8000` or change BASE_URL in the JS file)

---

## How to embed into a book

If your book publishing platform allows adding a small snippet of HTML and JavaScript, copy `chat_widget.html` or use `chat_widget.js` with the HTML scaffolding. The widget can run `Ask` queries against the running FastAPI backend.

To provide a selected-text-only query, ensure the reader can highlight text and click the 'Ask About Selection' button — the UI sends the highlighted text to the backend and the backend responds using only that text.

---

## Notes & Improvements

- This is a sample project meant to demonstrate patterns. For production:
  - Use authentication and secure the backend endpoints
  - Add input validation, rate limiting, and request size controls
  - Improve chunking logic using tokenization to better match embedding token budgets
  - Use the full OpenAI Agents or ChatKit for advanced multi-step agent behaviors and tools
  - Add an embeddable ChatKit Widget using the OpenAI ChatKit SDK for a more integrated UX


## Example Usage (curl)

```powershell
# Query without selected text
curl -X POST -H "Content-Type: application/json" -d '{"question": "What is RAG?"}' http://localhost:8000/query

# Query with selected text
curl -X POST -H "Content-Type: application/json" -d '{"question": "Summarize", "selected_text": "This is a sample chapter for the sample book." }' http://localhost:8000/query
```

---

If you’d like, I can now add a ChatKit Widget example (JS SDK) integrated with the backend, include a proper ChatKit-based web UI (React + ChatKit), or extend the backend to use the OpenAI Agents SDK in Python for multi-step agent orchestration. Tell me which you prefer. 
