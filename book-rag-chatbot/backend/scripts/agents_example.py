# Example pseudocode for orchestrating an agent using retrieval + tools.
# NOTE: The exact SDK surface for 'Agents' can change; adapt to the SDK you use.

from app.openai_client import generate_answer_with_context
from app.qdrant_client import qdrant_service

# Example tool: retrieval tool
# The agent could call this tool when it needs to fetch context for a query

def retrieval_tool(book_id, query, k=5):
    # embed query and search in Qdrant
    from app.openai_client import embed_texts
    emb = embed_texts([query])[0]
    results = qdrant_service.search('books', emb, top=k)
    contexts = []
    for r in results:
        contexts.append({'text': r.payload['text'], 'meta': r.payload})
    return contexts

# Example orchestration method: agent receives user question
# 1) decides whether to use retrieval tool or selected text
# 2) when it uses retrieval tool, it will generate an answer using those contexts


if __name__ == '__main__':
    q = 'What is RAG?'
    contexts = retrieval_tool('sample-book', q)
    answer = generate_answer_with_context(q, contexts)
    print(answer)
