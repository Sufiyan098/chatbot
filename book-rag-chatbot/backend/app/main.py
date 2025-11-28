from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import logging
from .ingest import ingest_book
from .retrieve import retrieve_and_answer
from .neon_client import init_db
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title='Book RAG Chatbot')

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class IngestRequest(BaseModel):
    book_id: str
    text: str
    chapter: Optional[str] = None

class QueryRequest(BaseModel):
    question: str
    book_id: Optional[str] = None
    selected_text: Optional[str] = None
    k: int = 5

@app.on_event("startup")
async def startup_event():
    # Create Neon DB tables
    init_db()

@app.post('/ingest')
async def ingest(req: IngestRequest):
    if not req.book_id or not req.text:
        raise HTTPException(status_code=400, detail='book_id and text are required')
    try:
        res = ingest_book(req.book_id, req.text, req.chapter)
        return res
    except Exception as e:
        logging.exception('Ingest failed')
        raise HTTPException(status_code=500, detail=str(e))

@app.post('/query')
async def query(req: QueryRequest):
    if not req.question:
        raise HTTPException(status_code=400, detail='question is required')
    try:
        res = retrieve_and_answer(req.question, book_id=req.book_id, selected_text=req.selected_text, k=req.k)
        return res
    except Exception as e:
        logging.exception('Query failed')
        raise HTTPException(status_code=500, detail=str(e))

@app.get('/health')
async def health():
    return {"status": "ok"}


# Optionally serve a simple HTML chat widget from the /widget route or from static/static files.

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
