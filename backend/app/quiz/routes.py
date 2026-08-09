from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import SessionLocal
from app.quiz.schemas import (
    QuizCreate,
    QuizResponse,
    QuestionCreate,
    QuestionResponse
)
from app.quiz.services import (
    create_quiz,
    get_all_quizzes,
    create_question,
    get_questions_by_quiz
)

router = APIRouter(
    prefix="/api/quizzes",
    tags=["Quizzes"]
)


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=QuizResponse)
def create_new_quiz(
    quiz: QuizCreate,
    db: Session = Depends(get_db)
):
    return create_quiz(db, quiz)


@router.get("/", response_model=list[QuizResponse])
def get_quizzes(
    db: Session = Depends(get_db)
):
    return get_all_quizzes(db)

@router.post(
    "/{quiz_id}/questions",
    response_model=QuestionResponse
)
def create_new_question(
    quiz_id: int,
    question: QuestionCreate,
    db: Session = Depends(get_db)
):
    question.quiz_id = quiz_id
    return create_question(db, question)


@router.get(
    "/{quiz_id}/questions",
    response_model=list[QuestionResponse]
)
def get_quiz_questions(
    quiz_id: int,
    db: Session = Depends(get_db)
):
    return get_questions_by_quiz(db, quiz_id)