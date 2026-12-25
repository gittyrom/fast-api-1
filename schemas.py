from pydantic import BaseModel, Field

class AskRequest(BaseModel):
     question: str

class QuestionRequest(BaseModel): 
     topic: str 
     difficulty: str
class EvaluateRequest(BaseModel):
    question: str
    answer: str

class EvaluationResult(BaseModel):
    grade: int = Field(ge=0, le=100)
    feedback: str

class CorrectionResult(BaseModel):
    correct_answer: str = Field(description="The correct answer with a clear explanation, as plain text, not JSON")

class EvaluateResponse(BaseModel):
    grade: int
    feedback: str
    correct_answer: str | None = None
