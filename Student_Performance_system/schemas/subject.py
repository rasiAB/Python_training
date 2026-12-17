from pydantic import BaseModel, Field, ConfigDict


# Schema for receiving subject details
class SubjectCreate(BaseModel):

    subject_name: str = Field(
        min_length=2,
        max_length=100
    )

    marks: int = Field(
        ge=0,
        le=100
    )


# Schema for returning subject details
class SubjectResponse(BaseModel):

    id: int
    student_id: int
    subject_name: str
    marks: int

    model_config = ConfigDict(from_attributes=True)#allows Pydantic to read values directly from our SQLAlchemy Subject object.


class SubjectUpdate(BaseModel):

    subject_name: str = Field(
        min_length=2,
        max_length=100
    )

    marks: int = Field(
        ge=0,
        le=100
    )
