
from sqlalchemy import Integer, String, ForeignKey, CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.connection import Base

#Base is the parent class that we created using SQLAlchemy's DeclarativeBase, We are telling SQLAlchemy that these Python classes represent database tables.
class Subject(Base):

    # Name of the PostgreSQL table
    __tablename__ = "subjects"

    # Table columns
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )
    #how to handle associated Subject objects when a student is deleted through the ORM relationship.
    student_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("students.id", ondelete="CASCADE"),#It connects the subjects table with the students table ,if the referenced student is deleted, PostgreSQL can delete the related subject rows too
        nullable=False
    )

    subject_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    marks: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    # Database-level validation
    __table_args__ = (
        CheckConstraint(
            "marks >= 0 AND marks <= 100",
            name="check_marks_range"
        ),
    )

    # Relationship with Student model
    student: Mapped["Student"] = relationship(
        "Student",
        back_populates="subjects"#These two relationships allow us to navigate between the objects.
    )

    def __repr__(self):
        return f"Subject(name={self.subject_name}, marks={self.marks})"
