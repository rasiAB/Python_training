
from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship#to represent that connection between Student and Subject objects in Python.

from database.connection import Base


class Student(Base):

    # Name of the PostgreSQL table
    __tablename__ = "students"

    # Table columns
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    roll_no: Mapped[int] = mapped_column(
        Integer,
        unique=True,
        nullable=False
    )

    student_type: Mapped[str] = mapped_column(
        String(20),
        default="regular",
        nullable=False
    )

    sport: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True
    )

    # Relationship with Subject model
    subjects: Mapped[list["Subject"]] = relationship(
        "Subject",
        back_populates="student",
        cascade="all, delete-orphan"
    )

    def __repr__(self):#representation of an object.
        return f"Student(id={self.id}, name={self.name}, roll_no={self.roll_no})"
