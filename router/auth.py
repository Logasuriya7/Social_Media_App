from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from entity.model import model
from auth.dependency import get_current_user

from service.user import Register_User, login_user as login_service
from schema.user import UserCreate, UserLogin
from dependencies.database import get_db

router = APIRouter()

@router.post("/register")
def resgister_user(user: UserCreate, db: Session = Depends(get_db)):
    return Register_User(db,user)


@router.post("/login")
def login(user: UserLogin, db: Session = Depends(get_db)):
    return login_service(db, user)

@router.delete("/delete_user")
def delete_account(db:Session = Depends(get_db), current_user: model = Depends(get_current_user)):
    db.delete(current_user)
    db.commit()
    return {"message": "Account deleted"}