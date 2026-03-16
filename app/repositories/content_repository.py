from __future__ import annotations

from typing import Iterable, List

from sqlalchemy.orm import Session

from app.models.chunk import Chunk
from app.models.source import Source


class ContentRepository:
    def __init__(self, db: Session):
        self.db = db

    def create_source(self, source: Source) -> Source:
        self.db.add(source)
        self.db.commit()
        self.db.refresh(source)
        return source

    def get_source(self, source_id: str) -> Source | None:
        return self.db.query(Source).filter(Source.id == source_id).first()

    def create_chunks(self, chunks: Iterable[Chunk]) -> List[Chunk]:
        self.db.add_all(chunks)
        self.db.commit()
        for c in chunks:
            self.db.refresh(c)
        return list(chunks)

    def list_chunks_for_source(self, source_id: str) -> List[Chunk]:
        return (
            self.db.query(Chunk)
            .filter(Chunk.source_id == source_id)
            .order_by(Chunk.chunk_index)
            .all()
        )

    def get_chunk(self, chunk_id: str) -> Chunk | None:
        return self.db.query(Chunk).filter(Chunk.id == chunk_id).first()
