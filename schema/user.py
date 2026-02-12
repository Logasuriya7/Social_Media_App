from pydantic import BaseModel, EmailStr, field_validator, Field
import re
from datetime import datetime

class UserCreate(BaseModel):
    name:str  = Field(min_length=1)
    email:EmailStr
    password:str 

    @field_validator("password")
    @classmethod
    def validate_password(cls, value):
        if len(value) < 8:
            raise ValueError("Password must cointain atleast 8 characters")
        if not re.search(r"[A-Z]", value):
            raise ValueError("password must contain atleat one uppercase character")
        if not re.search(r"[a-z]", value):
            raise ValueError("password must contain at leat one lowercase character")
        if not re.search(r"\d", value):
            raise ValueError("password must conatain at least one didgit")
        if not re.search(r"[@#$%^&*]", value):
            raise ValueError("password must contain atleast one special character")
        return value


class UserLogin(BaseModel):
    email:EmailStr
    password:str

class UserResponse(BaseModel):
    id:int
    name:str
    email:EmailStr
    created_at:datetime

    class Config:
        orm_mode = True