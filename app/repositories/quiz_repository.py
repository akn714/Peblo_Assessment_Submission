from __future__ import annotations

from typing import Any, List, Optional

from sqlalchemy.orm import Session

from app.models.answer import Answer
from app.models.question import Question
from app.models.student import Student


class QuizRepository:
    def __init__(self, db: Session):
        self.db = db

    def create_questions(self, questions: List[Question]) -> List[Question]:
        self.db.add_all(questions)
        self.db.commit()
        for q in questions:
            self.db.refresh(q)
        return questions

    def list_questions(
        self,
        topic: Optional[str] = None,
        difficulty: Optional[str] = None,
        limit: int = 10,
    ) -> List[Question]:
        query = self.db.query(Question)
        if topic:
            query = query.join(Question.chunk).filter(Question.chunk.has(topic=topic))
        if difficulty:
            query = query.filter(Question.difficulty == difficulty)
        return query.limit(limit).all()

    def get_question(self, question_id: int) -> Optional[Question]:
        return self.db.query(Question).filter(Question.id == question_id).first()

    def get_student(self, student_id: str) -> Optional[Student]:
        return self.db.query(Student).filter(Student.id == student_id).first()

    def create_student(self, student: Student) -> Student:
        self.db.add(student)
        self.db.commit()
        self.db.refresh(student)
        return student

    def upsert_student_difficulty(self, student_id: str, difficulty: str) -> Student:
        student = self.get_student(student_id)
        if not student:
            raise ValueError("Student must exist to update difficulty")
        student.difficulty_level = difficulty
        self.db.commit()
        self.db.refresh(student)
        return student

    def create_answer(self, answer: Answer) -> Answer:
        self.db.add(answer)
        self.db.commit()
        self.db.refresh(answer)
        return answer

    def get_student_progress(self, student_id: str) -> dict[str, Any]:
        student = self.get_student(student_id)
        if not student:
            return None

        total = self.db.query(Answer).filter(Answer.student_id == student_id).count()
        correct = (
            self.db.query(Answer)
            .filter(Answer.student_id == student_id, Answer.is_correct.is_(True))
            .count()
        )
        accuracy = float(correct) / total if total > 0 else 0.0
        return {
            "student_id": student.id,
            "name": student.name,
            "difficulty_level": student.difficulty_level,
            "total_answers": total,
            "correct_answers": correct,
            "accuracy": accuracy,
        }
