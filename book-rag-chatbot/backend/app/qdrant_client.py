from qdrant_client import QdrantClient
from qdrant_client.http.models import VectorParams, Distance
from .config import settings
import logging

class QdrantService:
    def __init__(self):
        # Qdrant Cloud: pass API key via api_key param and host
        if not settings.QDRANT_URL:
            raise ValueError("QDRANT_URL not configured in environment")
        self.client = QdrantClient(
            url=settings.QDRANT_URL,
            api_key=settings.QDRANT_API_KEY,
            prefer_grpc=False
        )

    def ensure_collection(self, collection_name, vector_size):
        try:
            collections = [c.name for c in self.client.get_collections().collections]
        except Exception:
            logging.exception('Could not list collections')
            collections = []
        if collection_name not in collections:
            # Create the collection; do not drop existing data
            try:
                self.client.create_collection(
                    collection_name=collection_name,
                    vectors_config=VectorParams(size=vector_size, distance=Distance.COSINE),
                )
            except Exception:
                logging.exception('Failed to create collection {collection_name}')

    def upsert_vectors(self, collection_name, vectors):
        # vectors list of dicts: {"id": id, "vector": [...], "payload": {...}}
        try:
            self.client.upsert(collection_name=collection_name, points=vectors)
        except Exception:
            logging.exception('Failed to upsert vectors')

    def search(self, collection_name, embedding, top=5, filter=None):
        # filter optional qdrant filter
        try:
            res = self.client.search(collection_name=collection_name, query_vector=embedding, limit=top, with_payload=True)
        except Exception:
            logging.exception('Search failed')
            return []
        return res

qdrant_service = QdrantService()
