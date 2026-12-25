from client import client
from prompts import TEACHER_PROMPT, EVALUATE_PROMPT
from schemas import AskRequest, QuestionRequest, EvaluateRequest, EvaluationResult, CorrectionResult


def ask(request: AskRequest):
    messages = [
        {
            "role": "developer",
            "content": TEACHER_PROMPT
        },
        {
            "role": "user",
            "content": request.question
        }
    ]
    response = client.responses.create(
        model="gpt-6-luna",
        input=messages
    )
    return {"answer": response.output_text}


def question(request: QuestionRequest):
    messages = [
        {
            "role": "developer",
            "content": TEACHER_PROMPT
        },
        {
            "role": "user",
           "content": f"Please provide a {request.difficulty} programming question about {request.topic}. Do not provide the solution."
        }
    ]
    response = client.responses.create(
        model="gpt-6-luna",
        input=messages
    )
    return {"question": response.output_text}


def evaluate(request: EvaluateRequest):
    response = client.responses.parse(
        model="gpt-6-luna",
        instructions=EVALUATE_PROMPT,
        input=f"""
        Return the evaluation as JSON.

        Question: {request.question}

        Student answer: {request.answer}
        """,
        text_format=EvaluationResult
    )

    result = response.output_parsed

    grade = result.grade
    feedback = result.feedback
    correct_answer = None

    if grade < 80:
        correction = client.responses.parse(
            model="gpt-6-luna",
            previous_response_id=response.id,
            instructions=TEACHER_PROMPT,
            input="Please provide the correct answer to the programming question and explain it clearly.",
            text_format=CorrectionResult
        )

        correct_answer = correction.output_parsed.correct_answer

    return {
        "grade": grade,
        "feedback": feedback,
        "correct_answer": correct_answer
    }
