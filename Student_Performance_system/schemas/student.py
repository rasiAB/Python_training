
from pydantic import BaseModel, Field, ConfigDict
from typing import Literal


# Schema for receiving student details
class StudentCreate(BaseModel):#All these schemas inherit from Pydantic's BaseModel as It gives us data validation and serialization features.

    name: str = Field(min_length=2, max_length=100)

    roll_no: int = Field(gt=0)

    student_type: Literal["regular", "sports"] = "regular"#means the user can only enter regulr or sports

    sport: str | None = None


# Schema for sending student details as response
class StudentResponse(BaseModel):

    id: int
    name: str
    roll_no: int
    student_type: str
    sport: str | None

    # Allows Pydantic to read values from SQLAlchemy objects
    model_config = ConfigDict(from_attributes=True)#This allows Pydantic to read values from an object's attributes, such as a SQLAlchemy Student object.


# Schema for updating student details
class StudentUpdate(BaseModel):

    name: str = Field(min_length=2, max_length=100)

    roll_no: int = Field(gt=0)

    student_type: Literal["regular", "sports"]

    sport: str | None

class PerformanceResponse(BaseModel):
    student_id: int
    student_name: str
    total_marks: int
    average_marks: float
    grade: str | None