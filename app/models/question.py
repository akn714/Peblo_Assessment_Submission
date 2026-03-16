import json
from typing import Any

from sqlalchemy import Column, DateTime, ForeignKey, Integer, JSON, String, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base


class Question(Base):
    __tablename__ = "questions"

    id = Column(Integer, primary_key=True, index=True)
    source_chunk_id = Column(String, ForeignKey("chunks.id", ondelete="CASCADE"), nullable=False, index=True)
    question = Column(Text, nullable=False)
    type = Column(String, nullable=False)
    options = Column(JSON, nullable=True)
    answer = Column(String, nullable=False)
    difficulty = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    chunk = relationship("Chunk", back_populates="questions")

    def as_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "source_chunk_id": self.source_chunk_id,
            "question": self.question,
            "type": self.type,
            "options": self.options,
            "answer": self.answer,
            "difficulty": self.difficulty,
        }
