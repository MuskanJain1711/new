from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI()

class Question(BaseModel):
    question: str
    options: List[str]
    correct_answer: str

class Quiz(BaseModel):
    title: str
    questions: List[Question]

class SubmitAnswer(BaseModel):
    answer: List[str]


quizes = []

@app.post("/quiz")
def create_quiz(quiz: Quiz):
    quiz_data = quiz.dict()
    quiz_id = len(quizes)

    quizes.append({
        "id": quiz_id,
        "title": quiz_data["title"],
        "questions": quiz_data["questions"]
    })

    return {
        "message": "Quiz created",
        "quiz_id": quiz_id
    }


@app.get("/quiz/{quiz_id}")
def get_quiz(quiz_id: int):
    if quiz_id >= len(quizes):
        raise HTTPException(status_code=404, detail="Quiz not found")
    
    return quizes[quiz_id]


