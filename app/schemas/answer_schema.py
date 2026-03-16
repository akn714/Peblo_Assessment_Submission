from pydantic import BaseModel, Field


class SubmitAnswerRequest(BaseModel):
    student_id: str = Field(..., example="S001")
    question_id: int = Field(..., example=1)
    selected_answer: str = Field(..., example="B")


class SubmitAnswerResponse(BaseModel):
    correct: bool
    next_difficulty: str


class StudentProgressResponse(BaseModel):
    student_id: str
    name: str
    difficulty_level: str
    total_answers: int
    correct_answers: int
    accuracy: float
