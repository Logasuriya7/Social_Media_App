from pydantic import BaseModel, Field
from datetime import datetime

class CommentCreate(BaseModel):
    description: str

class CommentResponse(BaseModel):
    id: int
    description: str = Field(min_length=1)
    user_id: int
    post_id: int
    created_at: datetime

    class Config:
        orm_mode = True