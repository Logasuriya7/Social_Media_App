from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from entity.database import Base

class post(Base):
    __tablename__ = "posts"
    id = Column(Integer, primary_key= True, index= True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=False)
    owner_id = Column(Integer, ForeignKey("social_media.id", ondelete="SET NULL"), nullable = True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    

    owner = relationship("model")