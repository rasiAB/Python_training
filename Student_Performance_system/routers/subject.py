from fastapi import APIRouter, Depends, HTTPException, status,Response
from sqlalchemy.orm import Session
from sqlalchemy import select

from database.connection import get_db
from models.student import Student
from models.subject import Subject
from schemas.subject import (
    SubjectCreate,
    SubjectResponse,
    SubjectUpdate
)
router = APIRouter(
    tags=["Subjects"]#groups the endpoints under Subjects in Swagger UI
)

@router.get("/students/{student_id}/subjects/", response_model=list[SubjectResponse])
def get_student_subjects(
    student_id: int,
    db: Session = Depends(get_db)
):
    # Check whether the student exists
    student = db.scalar(
        select(Student).where(Student.id == student_id)
    )

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    # Fetch all subjects belonging to this student
    subjects = db.scalars(
        select(Subject).where(Subject.student_id == student_id)
    ).all()

    return subjects


@router.post(
    "/students/{student_id}/subjects/",
    response_model=SubjectResponse,
    status_code=status.HTTP_201_CREATED
)
def add_subject(
    student_id: int,
    subject_data: SubjectCreate,#This receives the JSON body sent by the user.
    db: Session = Depends(get_db)
):

    # Step 1: Check whether the student exists
    student = db.scalar(
        select(Student).where(Student.id == student_id)
    )

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    # Step 2: Create a new subject
    new_subject = Subject(
        student_id=student_id,
        **subject_data.model_dump()# converts the Pydantic object into a Python dictionary.
    )

    # Step 3: Save the subject
    db.add(new_subject)
    db.commit()
    db.refresh(new_subject)

    # Step 4: Return the created subject
    return new_subject


@router.get(
    "/subjects/{subject_id}",
    response_model=SubjectResponse
)
def get_subject_by_id(
    subject_id: int,
    db: Session = Depends(get_db)
):

    # Step 1: Find the subject using its ID
    subject = db.scalar(#We use scalar because we expect one subject record.
        select(Subject).where(Subject.id == subject_id)
    )

    # Step 2: Check whether the subject exists
    if subject is None:
        raise HTTPException(
            status_code=404,
            detail="Subject not found"
        )

    # Step 3: Return the subject
    return subject


@router.put(
    "/subjects/{subject_id}",
    response_model=SubjectResponse
)
def update_subject(
    subject_id: int,
    subject_data: SubjectUpdate,
    db: Session = Depends(get_db)
):

    # Step 1: Find the existing subject
    subject = db.scalar(
        select(Subject).where(Subject.id == subject_id)
    )

    # Step 2: Check whether the subject exists
    if subject is None:
        raise HTTPException(
            status_code=404,
            detail="Subject not found"
        )

    # Step 3: Update the subject details
    subject.subject_name = subject_data.subject_name
    subject.marks = subject_data.marks

    # Step 4: Save the changes
    db.commit()
    db.refresh(subject)

    # Step 5: Return the updated subject
    return subject


@router.delete(
    "/subjects/{subject_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    response_class=Response
)
def delete_subject(
    subject_id: int,
    db: Session = Depends(get_db)
):

    # Step 1: Find the subject
    subject = db.scalar(
        select(Subject).where(Subject.id == subject_id)
    )

    # Step 2: Check whether the subject exists
    if subject is None:
        raise HTTPException(
            status_code=404,
            detail="Subject not found"
        )

    # Step 3: Delete the subject
    db.delete(subject)

    # Step 4: Save the deletion
    db.commit()

    return None
