
from fastapi import FastAPI
from routers import student, subject

# Database configuration
#- Base: Used by our database models.
# engine: Used to communicate with PostgreSQL.
from database.connection import Base, engine

#  Import models so SQLAlchemy knows about the tables
from models.student import Student
from models.subject import Subject


# Create FastAPI application
app = FastAPI(
    title="Student Performance Management System",
    description="Backend APIs for managing students and their academic performance",
    version="1.0.0"
)


# Create database tables if they don't exist
Base.metadata.create_all(bind=engine)#this will check all the registered database models and create their corresponding tables in PostgreSQL if they don't already exist


# Register student and subject router
app.include_router(student.router)
app.include_router(subject.router)

# Home endpoint
@app.get("/")
def home():

    return {
        "message": "Welcome to Student Performance Management System"
    }
