
import os

from dotenv import load_dotenv
from sqlalchemy import create_engine, text, URL
from sqlalchemy.orm import DeclarativeBase, sessionmaker


#  Load environment variables
load_dotenv()


# : Get database credentials
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", "5432"))
DB_NAME = os.getenv("DB_NAME")


#  Check required credentials
if not all([DB_USER, DB_PASSWORD, DB_NAME]):
    raise ValueError("Database credentials are missing in .env")


#  Create database URL safely
DATABASE_URL = URL.create(
    drivername="postgresql+psycopg",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME
)


#  Create database engine
engine = create_engine(
    DATABASE_URL,
    echo=True#tells SQLAlchemy to print the SQL statements it executes in the terminal.
)


#  Create session factory
SessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,#Changes are not automatically committed. We explicitly call commit().
    autoflush=False
)


#  Create Base class
class Base(DeclarativeBase):#It maintains metadata about the database tables that our models define.
    pass


#Database session dependency
def get_db():

    db = SessionLocal()

    try:
        yield db#Because we want the database session to remain available while the API function is executing.

    finally:
        db.close()


# Test database connection
if __name__ == "__main__":

    with engine.connect() as connection:

        result = connection.execute(
            text("SELECT current_database()")
        )

        database_name = result.scalar_one()#How SQLAlchemy retrieves ORM objects

        print("\nDatabase connected successfully!")
        print("Connected database:", database_name)
