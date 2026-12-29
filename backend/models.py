
from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime, timezone

from database import Base


class Calculation(Base):
        __tablename__ = "calculations"

        id = Column(Integer, primary_key=True, index=True)
        first_name = Column(String(100), nullable=False)
        second_name = Column(String(100), nullable=False)
        compatibility_score = Column(Integer, nullable=False)
        created_at = Column(
                DateTime(timezone=True),
                default=lambda: datetime.now(timezone.utc)
                )
