from datetime import datetime

from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from app.database import Base


class Answer(Base):
    __tablename__ = "answers"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(String, ForeignKey("students.id", ondelete="CASCADE"), nullable=False, index=True)
    question_id = Column(Integer, ForeignKey("questions.id", ondelete="CASCADE"), nullable=False, index=True)
    selected_answer = Column(String, nullable=False)
    is_correct = Column(Boolean, nullable=False)
    difficulty_at_time = Column(String, nullable=False)
    timestamp = Column(DateTime(timezone=True), default=datetime.utcnow)

    student = relationship("Student", back_populates="answers")
