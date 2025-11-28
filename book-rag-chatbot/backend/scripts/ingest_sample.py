from app.ingest import ingest_book

SAMPLE_BOOK_ID = 'sample-book'

SAMPLE_TEXT = """
This is a sample chapter for the sample book. This book serves as a demonstration of the RAG architecture.

The RAG chatbot should be able to find passages, retrieve them via embeddings, and answer questions grounded in these passages.

We also want the system to answer questions based only on user-selected text portions if the user requests that option.
"""

if __name__ == '__main__':
    result = ingest_book(SAMPLE_BOOK_ID, SAMPLE_TEXT, chapter='intro')
    print(result)
