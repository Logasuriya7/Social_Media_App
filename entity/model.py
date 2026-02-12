from sqlalchemy import Column, Integer, Boolean, String, DateTime;
from sqlalchemy.sql import func;
from entity.database import Base;

class model(Base):
    __tablename__ = "social_media"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50))
    email = Column(String(100), nullable=False, index=True, unique=True)
    password = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())