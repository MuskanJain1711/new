from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

students = []

class Student(BaseModel):
    id: int
    name: str
    marks: int

@app.get("/")
def home():
    return{"message": "Student App running"}


@app.post("/add")
def add_student(student_list: List[Student]):

    for student in student_list:
        students.append(student.dict())
    return {
        "message": "Student added successfully",
        "data": student
    }


@app.get("/ranking")
def ranking():

    sorted_students = sorted(
        students,
        key=lambda x: x["marks"],
        reverse = True
    )
    rank = 1

    for student in sorted_students:
        student["rank"] = rank
        rank += 1

    return sorted_students


@app.delete("/delete/{student_id}")
def delete_student(student_id: int):

    for student in students:
        if student["id"] == student_id:
            students.remove(student)

            return {
                "message": "Student deleted successfully"
            }
        

    return{"message": "Student not found"}

