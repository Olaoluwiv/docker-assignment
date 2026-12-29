
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# SQLite database location
import os

DATABASE_PATH = os.getenv("DATABASE_PATH", "./love_calculator.db")
DATABASE_URL = f"sqlite:///{DATABASE_PATH}"

# Create database engine
engine = create_engine(
            DATABASE_URL,
                connect_args={"check_same_thread": False}
                )

# Create database sessions
SessionLocal = sessionmaker(
            autocommit=False,
                autoflush=False,
                    bind=engine
                    )

# Base class for database models
Base = declarative_base()

# Database session dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
