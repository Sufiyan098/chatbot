import os
import openai
from .config import settings
import logging

openai.api_key = settings.OPENAI_API_KEY
if not openai.api_key:
    logging.warning('OPENAI_API_KEY is not set. Calls to the API will fail.')

EMBED_MODEL = os.environ.get('OPENAI_EMBED_MODEL', 'text-embedding-3-small')
CHAT_MODEL = os.environ.get('OPENAI_CHAT_MODEL', 'gpt-4o-mini')


def embed_texts(texts):
    # texts: List[str]
    try:
        resp = openai.Embedding.create(input=texts, model=EMBED_MODEL)
        embeddings = [r['embedding'] for r in resp['data']]
        return embeddings
    except Exception:
        logging.exception('Embedding API call failed')
        raise


def generate_answer_with_context(question, contexts, max_tokens=512, temperature=0.0, user_id=None):
    # contexts: list of dicts with 'text' and 'meta'
    # Build a system prompt to enforce the constraint
    system_prompt = (
        "You are a helpful assistant that must answer user questions using ONLY the provided passage(s). "
        "If the answer cannot be found in the passages, say 'I don't know' and do not speculate."
    )

    # Aggregate contexts into a string with citations
    context_texts = []
    for i, c in enumerate(contexts):
        meta = c.get('meta', {})
        citation = f"(source: book={meta.get('book_id')}, chapter={meta.get('chapter')}, chunk_id={meta.get('chunk_id')})"
        context_texts.append(f"---\nContext {i+1} {citation}\n{c['text']}\n---")

    context_block = "\n\n".join(context_texts)

    prompt = (
        "Context:\n" + context_block + "\n\nUser question:\n" + question + "\n\nAnswer the question using ONLY the content in the context and include citations like (source: chapter:chunk_id)."
    )

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": prompt},
    ]

    response = openai.ChatCompletion.create(
        model=CHAT_MODEL,
        messages=messages,
        temperature=temperature,
        max_tokens=max_tokens
    )

    try:
        return response['choices'][0]['message']['content']
    except Exception:
        logging.exception('Chat completion response malformed')
        raise
