from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String, Text
from sqlalchemy.sql import select
from .config import settings

engine = create_engine(settings.NEON_DB_URL)
metadata = MetaData()

chunks = Table(
    'chunks',
    metadata,
    Column('id', Integer, primary_key=True, autoincrement=True),
    Column('book_id', String, nullable=False),
    Column('chapter', String, nullable=True),
    Column('chunk_id', String, nullable=False),
    Column('qdrant_point_id', String, nullable=False),
    Column('text', Text, nullable=False)
)

def init_db():
    metadata.create_all(engine)


def insert_chunk(book_id, chapter, chunk_id, qdrant_point_id, text):
    with engine.connect() as conn:
        ins = chunks.insert().values(
            book_id=book_id,
            chapter=chapter,
            chunk_id=chunk_id,
            qdrant_point_id=qdrant_point_id,
            text=text
        )
        conn.execute(ins)
        conn.commit()


def get_chunks_by_book(book_id):
    with engine.connect() as conn:
        res = conn.execute(select([chunks]).where(chunks.c.book_id == book_id)).fetchall()
        return [dict(r) for r in res]


# Optionally add other methods for querying, deleting, etc.
