from pydantic import BaseModel, Field


class IngestRequest(BaseModel):
    title: str = Field(..., example="My Math Book")
    grade: int = Field(..., ge=1, le=12, example=3)
    subject: str = Field(..., example="Math")
