from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.models.question import Question
from app.repositories.content_repository import ContentRepository
from app.repositories.quiz_repository import QuizRepository
from app.schemas.question_schema import GenerateQuizRequest, QuizQueryParams, QuizQuestion
from app.services.quiz_generation_service import generate_questions_from_chunk
from app.database import get_db

router = APIRouter()


@router.post("/generate-quiz")
def generate_quiz(request: GenerateQuizRequest, db: Session = Depends(get_db)):
    """Generate quiz questions for a given source."""
    content_repo = ContentRepository(db)
    quiz_repo = QuizRepository(db)

    source = content_repo.get_source(request.source_id)
    if not source:
        raise HTTPException(status_code=404, detail="Source not found")

    chunks = content_repo.list_chunks_for_source(source.id)
    if not chunks:
        raise HTTPException(status_code=400, detail="No chunks found for source")

    questions_to_create: list[Question] = []
    for chunk in chunks:
        # Generate questions for the chunk
        try:
            generated = generate_questions_from_chunk(chunk.text)
        except Exception as exc:
            raise HTTPException(status_code=502, detail=str(exc))

        for item in generated:
            question_text = item.get("question")
            if not question_text:
                continue

            q = Question(
                source_chunk_id=chunk.id,
                question=question_text,
                type=item.get("type", "MCQ"),
                options=item.get("options"),
                answer=item.get("answer", ""),
                difficulty=item.get("difficulty", "easy"),
            )
            questions_to_create.append(q)

    created = quiz_repo.create_questions(questions_to_create)
    return {"created": len(created)}


@router.get("/quiz")
def get_quiz(
    topic: str | None = None,
    difficulty: str | None = None,
    limit: int = 10,
    db: Session = Depends(get_db),
) -> list[QuizQuestion]:
    quiz_repo = QuizRepository(db)
    questions = quiz_repo.list_questions(topic=topic, difficulty=difficulty, limit=limit)

    return [
        QuizQuestion(
            question_id=q.id,
            question=q.question,
            type=q.type,
            options=q.options,
        )
        for q in questions
    ]
