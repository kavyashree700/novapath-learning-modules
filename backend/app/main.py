from fastapi import FastAPI

from app.quiz.routes import router as quiz_router


app = FastAPI(
    title="NovaPath Modules 8-11"
)


app.include_router(quiz_router)


@app.get("/")
def root():
    return {
        "message": "NovaPath backend is running"
    }