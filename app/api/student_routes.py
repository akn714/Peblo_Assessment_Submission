from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.models.answer import Answer
from app.models.student import Student
from app.repositories.quiz_repository import QuizRepository
from app.schemas.answer_schema import (
    StudentProgressResponse,
    SubmitAnswerRequest,
    SubmitAnswerResponse,
)
from app.services.adaptive_engine import next_difficulty
from app.database import get_db

router = APIRouter()


@router.post("/submit-answer", response_model=SubmitAnswerResponse)
def submit_answer(request: SubmitAnswerRequest, db: Session = Depends(get_db)):
    """Submit an answer and receive whether it was correct plus the next difficulty."""
    quiz_repo = QuizRepository(db)

    question = quiz_repo.get_question(request.question_id)
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")

    student = quiz_repo.get_student(request.student_id)
    if not student:
        student = quiz_repo.create_student(
            Student(id=request.student_id, name=request.student_id, difficulty_level="easy")
        )

    is_correct = str(request.selected_answer).strip().lower() == str(question.answer).strip().lower()
    next_level = next_difficulty(student.difficulty_level, is_correct)

    answer = Answer(
        student_id=student.id,
        question_id=question.id,
        selected_answer=request.selected_answer,
        is_correct=is_correct,
        difficulty_at_time=student.difficulty_level,
    )
    quiz_repo.create_answer(answer)
    quiz_repo.upsert_student_difficulty(student.id, next_level)

    return SubmitAnswerResponse(correct=is_correct, next_difficulty=next_level)


@router.get("/student-progress", response_model=StudentProgressResponse)
def student_progress(student_id: str, db: Session = Depends(get_db)):
    quiz_repo = QuizRepository(db)
    record = quiz_repo.get_student_progress(student_id)
    if not record:
        raise HTTPException(status_code=404, detail="Student not found")
    return StudentProgressResponse(**record)
