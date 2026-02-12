from pydantic import BaseModel, Field
from datetime import datetime

class CreatePost(BaseModel):
    title:str = Field(min_length = 1)
    description:str = Field(min_length = 1)

class UserResponse(BaseModel):
    id:int
    name:str

    class Config:
        from_attributes = True

class PostResponse(BaseModel):
    id:int
    title:str
    description:str
    comments: int
    likes: int
    owner:UserResponse | None
    created_at:datetime


    class Config:
        from_attributes = True

class PostResponsecreate(BaseModel):
    id:int
    title:str
    description:str
    owner:UserResponse | None
    created_at:datetime


    class Config:
        from_attributes = True