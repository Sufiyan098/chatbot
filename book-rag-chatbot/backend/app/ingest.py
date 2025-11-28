import uuid
import logging
from .openai_client import embed_texts
from .qdrant_client import qdrant_service
from .neon_client import insert_chunk
from .config import settings


def split_into_chunks(text, chunk_size=1000, overlap=200):
    """Split text into roughly chunk_size substrings with overlap to preserve context boundaries."""
    # Avoid throwing away whitespace or splitting in the middle of a word if possible
    words = text.split()
    chunks = []
    current = ""
    for word in words:
        if len(current) + 1 + len(word) > chunk_size:
            chunks.append(current.strip())
            # Start next chunk with overlap
            if overlap > 0:
                # Get last `overlap` characters from current to seed the next
                seed = chunks[-1][-overlap:] if len(chunks[-1]) > overlap else chunks[-1]
                current = seed + " " + word
            else:
                current = word
        else:
            current = (current + " " + word).strip()
    if current:
        chunks.append(current)
    return chunks


def ingest_book(book_id, text, chapter=None, collection_name=None):
    if collection_name is None:
        collection_name = settings.QDRANT_COLLECTION or 'books'

    chunks = split_into_chunks(text)
    try:
        embeddings = embed_texts(chunks)
    except Exception as e:
        logging.exception('Failed to embed chunks')
        raise

    # Ensure collection exists
    vector_size = len(embeddings[0]) if embeddings else 1536
    qdrant_service.ensure_collection(collection_name, vector_size)

    to_upsert = []
    for i, emb in enumerate(embeddings):
        point_id = str(uuid.uuid4())
        payload = {
            'book_id': book_id,
            'chapter': chapter,
            'chunk_id': f"{i}",
            'text': chunks[i]
        }
        to_upsert.append({
            'id': point_id,
            'vector': emb,
            'payload': payload
        })
        insert_chunk(book_id, chapter, f"{i}", point_id, chunks[i])

    try:
        qdrant_service.upsert_vectors(collection_name, to_upsert)
    except Exception:
        logging.exception('Failed to upsert to qdrant')
        raise
    return {'status': 'ok', 'book_id': book_id, 'chunks': len(chunks)}
