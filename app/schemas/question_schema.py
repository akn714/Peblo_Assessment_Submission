from __future__ import annotations

from typing import List, Optional

from pydantic import BaseModel, Field


class QuizQuestion(BaseModel):
    question_id: int
    question: str
    type: str
    options: Optional[List[str]] = None


class GenerateQuizRequest(BaseModel):
    source_id: str


class QuizQueryParams(BaseModel):
    topic: Optional[str] = None
    difficulty: Optional[str] = None
    limit: int = Field(10, gt=0, le=100)
