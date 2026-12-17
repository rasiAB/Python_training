
from fastapi import APIRouter, Depends, HTTPException, status , Response
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from sqlalchemy import select
from database.connection import get_db
from models.student import Student
from schemas.student import (
    StudentCreate,
    StudentResponse,
    StudentUpdate
)
from models.subject import Subject

from schemas.student import PerformanceResponse

from services.performance import (
    calculate_total,
    calculate_average,
    calculate_grade
)


# Create a student router
router = APIRouter(
    prefix="/students",#means all endpoints inside this router will start with /students
    tags=["Students"]#groups these endpoints under the Students section in Swagger.
)


# POST API: Register a new student
@router.post(
    "/",
    response_model=StudentResponse,
    status_code=status.HTTP_201_CREATED
)
def create_student(
    student_data: StudentCreate,
    db: Session = Depends(get_db)#Function that provides the database session.
):

    # Convert validated data into a SQLAlchemy Student object
    new_student = Student(**student_data.model_dump())# model dump onverts the Pydantic object into a Python dictionary.

    try:

        # Add student to database session
        db.add(new_student)

        # Save changes permanently in PostgreSQL
        db.commit()

        # Retrieve the generated ID and updated database values
        db.refresh(new_student)

        return new_student

    except IntegrityError:

        # Undo the failed transaction
        db.rollback()#This rolls back the failed transaction so that the session can be used again.

        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A student with this roll number already exists."
        )

# GET API: Retrieve all students
@router.get(
    "/",
    response_model=list[StudentResponse]#It defines the structure of one student's response But here we are returning multiple students.
)
def get_all_students(
    db: Session = Depends(get_db)#FastAPI provides a database session through get_db().
):

    # Fetch all student records from PostgreSQL
    students = db.scalars(select(Student)).all()

    # Return the list of students
    return students


# GET API: Retrieve a student by ID
@router.get(
    "/{student_id}",
    response_model=StudentResponse
)
def get_student_by_id(
    student_id: int,
    db: Session = Depends(get_db)
):

    # Search for the student using the provided ID
    student = db.scalar(
        select(Student).where(Student.id == student_id)
    )

    # Check whether the student exists
    if student is None:

        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    # Return the matching student
    return student


# PUT API: Update student details
@router.put(
    "/{student_id}",
    response_model=StudentResponse
)
def update_student(
    student_id: int,
    student_data: StudentUpdate,
    db: Session = Depends(get_db)
):

    # Step 1: Find the existing student
    student = db.scalar(
        select(Student).where(Student.id == student_id)#we first retrieve the existing student 
    )

    # Step 2: Check whether student exists
    if student is None:

        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    # Step 3: Update student attributes , student is an SQLAlchemy object representing an existing database record.
    student.name = student_data.name
    student.roll_no = student_data.roll_no
    student.student_type = student_data.student_type
    student.sport = student_data.sport

    try:

        # Step 4: Save updated information
        db.commit()

        # Step 5: Refresh student object
        db.refresh(student)#etrieves the latest database state into our existing Python object.

        return student

    except IntegrityError:

        # Undo failed database transaction
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="This roll number is already assigned to another student."
        )


# DELETE API: Delete a student
@router.delete(
    "/{student_id}",
    status_code=204,
    response_class=Response
)
def delete_student(
    student_id: int,
    db: Session = Depends(get_db)
):

    # Step 1: Find the student
    student = db.scalar(
        select(Student).where(Student.id == student_id)
    )

    # Step 2: Check if student exists
    if student is None:

        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    # Step 3: Mark student for deletion
    db.delete(student)# the student object for deletion in the current database session.

    # Step 4: Permanently save deletion
    db.commit()

    # Step 5: Return an empty response
    return None

###########now for calculating avg ,gradees and all

@router.get(
    "/{student_id}/performance",
    response_model=PerformanceResponse
)
def get_student_performance(
    student_id: int,
    db: Session = Depends(get_db)
):

    # Step 1: Find the student
    student = db.scalar(
        select(Student).where(Student.id == student_id)
    )

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    # Step 2: Fetch all subjects of the student
    subjects = db.scalars(
        select(Subject).where(Subject.student_id == student_id)
    ).all()

    # Step 3: Extract marks from the subject records
    marks = [subject.marks for subject in subjects]#we are using this bcoz Because our calculation functions accept a list of marks, not a list of SQLAlchemy Subject objects.

    # Step 4: Calculate total and average
    total = calculate_total(marks)
    average = calculate_average(marks)

    # Step 5: Calculate grade
    grade = calculate_grade(average) if marks else None

    # Step 6: Return the performance report
    return {
        "student_id": student.id,
        "student_name": student.name,
        "total_marks": total,
        "average_marks": average,
        "grade": grade
    }
