from pydantic import BaseModel


class QuizCreate(BaseModel):
    title: str
    topic_id: int
    difficulty: str


class QuizResponse(BaseModel):
    id: int
    title: str
    topic_id: int
    difficulty: str

    class Config:
        from_attributes = True

class QuestionCreate(BaseModel):
    quiz_id: int
    question_text: str
    question_type: str
    correct_answer: str
    explanation: str | None = None


class QuestionResponse(BaseModel):
    id: int
    quiz_id: int
    question_text: str
    question_type: str
    correct_answer: str
    explanation: str | None = None

    class Config:
        from_attributes = True

class QuizAttemptCreate(BaseModel):
    user_id: int
    quiz_id: int


class QuizAttemptResponse(BaseModel):
    id: int
    user_id: int
    quiz_id: int
    score: float
    total_questions: int
    correct_answers: int

    class Config:
        from_attributes = True