
from fastapi import FastAPI

app = FastAPI()#Creates a FastAPI application

# @app.get("/")#Creates a GET API endpoint
# def home():
#     return {"message": "this is the first code of learning fastapi"}

students = [
    {"id": 1, "name": "Rasika", "marks": 85},
    {"id": 2, "name": "Henry", "marks": 90}
]


# GET - Display all students
@app.get("/students")
def get_students():
    return students


# POST - Add a new student
@app.post("/students")
def add_student():
    new_student = {"id": 3, "name": "Rohan", "marks": 78}
    students.append(new_student)
    return {"message": "Student added successfully", "student": new_student}


# PUT - Update a student's complete details
@app.put("/students/1")
def update_student():
    for student in students:
        if student["id"] == 1:
            student["name"] = "Rasika Salgaonkar"
            student["marks"] = 95
            return {"message": "Student updated", "student": student}

    return {"message": "Student not found"}


# DELETE - Delete a student
@app.delete("/students/2")
def delete_student():
    for student in students:
        if student["id"] == 2:
            students.remove(student)
            return {"message": "Student deleted successfully"}

    return {"message": "Student not found"}
