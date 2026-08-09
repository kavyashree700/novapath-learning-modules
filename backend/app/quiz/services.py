from sqlalchemy.orm import Session

from app.quiz.models import Quiz, Question
from app.quiz.schemas import QuizCreate, QuestionCreate

def create_quiz(db: Session, quiz_data: QuizCreate):
    new_quiz = Quiz(
        title=quiz_data.title,
        topic_id=quiz_data.topic_id,
        difficulty=quiz_data.difficulty
    )

    db.add(new_quiz)
    db.commit()
    db.refresh(new_quiz)

    return new_quiz


def get_all_quizzes(db: Session):
    return db.query(Quiz).all()




def create_question(db: Session, question_data: QuestionCreate):
    new_question = Question(
        quiz_id=question_data.quiz_id,
        question_text=question_data.question_text,
        question_type=question_data.question_type,
        correct_answer=question_data.correct_answer,
        explanation=question_data.explanation
    )

    db.add(new_question)
    db.commit()
    db.refresh(new_question)

    return new_question


def get_questions_by_quiz(db: Session, quiz_id: int):
    return db.query(Question).filter(
        Question.quiz_id == quiz_id
    ).all()