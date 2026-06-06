from pydantic import BaseModel
from typing import Optional

class StudentCreate(BaseModel):
    name: str
    email: Optional[str] = None

class AnswerSubmission(BaseModel):
    student_id: int
    topic: str
    question: str
    answer: str
    correct_answer: str
    response_time_seconds: float = 0.0

class QuestionRequest(BaseModel):
    topic: str
    difficulty: str = "medium"
