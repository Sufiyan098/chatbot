import os
from dotenv import load_dotenv
load_dotenv()

class Settings:
    OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")
    QDRANT_URL = os.environ.get("QDRANT_URL")  # e.g. https://<host>.qdrant.cloud
    QDRANT_API_KEY = os.environ.get("QDRANT_API_KEY")
    NEON_DB_URL = os.environ.get("NEON_DB_URL")  # postgres url
    QDRANT_COLLECTION = os.environ.get("QDRANT_COLLECTION", "books")

settings = Settings()
