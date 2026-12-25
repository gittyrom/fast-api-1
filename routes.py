from fastapi import APIRouter

import services
from schemas import AskRequest, QuestionRequest, EvaluateRequest, EvaluateResponse

router = APIRouter()


@router.post("/ask")
def ask(request: AskRequest):
    return services.ask(request)


@router.post("/question")
def question(request: QuestionRequest):
    return services.question(request)


@router.post("/evaluate", response_model=EvaluateResponse)
def evaluate(request: EvaluateRequest):
    return services.evaluate(request)
