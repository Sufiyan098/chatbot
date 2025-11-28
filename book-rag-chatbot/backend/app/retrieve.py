from .openai_client import generate_answer_with_context, embed_texts
from .qdrant_client import qdrant_service
from .config import settings
import logging


def retrieve_and_answer(question, book_id=None, selected_text=None, k=5):
    # If selected_text provided, do only selected-text-based answer
    if selected_text:
        contexts = [{'text': selected_text, 'meta': {'book_id': book_id, 'chapter': None, 'chunk_id': 'selected'}}]
        answer = generate_answer_with_context(question, contexts)
        return {'answer': answer, 'sources': [{'type': 'selected_text'}]}

    # Otherwise retrieve from Qdrant: embed query and search
    try:
        query_embedding = embed_texts([question])[0]
    except Exception:
        logging.exception('Failed to embed query')
        raise
    collection_name = settings.QDRANT_COLLECTION or 'books'
    results = qdrant_service.search(collection_name, query_embedding, top=k)
    if not results:
        return {'answer': "I don't know", 'sources': []}

    contexts = []
    sources = []
    for r in results:
        payload = r.payload
        contexts.append({'text': payload.get('text'), 'meta': {
            'book_id': payload.get('book_id'),
            'chapter': payload.get('chapter'),
            'chunk_id': payload.get('chunk_id')
        }})
        sources.append({'book_id': payload.get('book_id'), 'chapter': payload.get('chapter'), 'chunk_id': payload.get('chunk_id')})

    try:
        answer = generate_answer_with_context(question, contexts)
    except Exception:
        logging.exception('LLM generation failed')
        raise
    return {'answer': answer, 'sources': sources}
