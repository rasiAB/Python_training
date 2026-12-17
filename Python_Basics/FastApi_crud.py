from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


class Student(BaseModel):
    name: str
    age: int
    course: str

students = {
    1: {
        "name": "Rasika",
        "age": 22,
        "course": "Computer Science"
    },

    2: {
        "name": "Lalit",
        "age": 23,
        "course": "Information Technology"
    }
}

#create -POST
#Our college now wants to register a new studnet
next_id = 3
@app.post("/students")
def create_student(student: Student):

    global next_id #this tells that we want to modify the next_id variable declared outside this function.

    students[next_id] = student.model_dump()#converts the Pydantic model into a Python dictionary.

    next_id += 1

    return {
        "message": "Student added successfully",
        # "student_id": next_id - 1,
        # "student": student
    }

#read - get

@app.get("/students")
def get_students():

    return students