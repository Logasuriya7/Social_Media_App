from sqlalchemy.orm import Session
from pydantic import EmailStr
from entity.model import model
from auth.security import hash_password



def create_user(db:Session, name:str, email:EmailStr, password:str):
    Model = model(
        name=name,
        email=email,
        password=hash_password(password)
    )
    db.add(Model)
    db.commit()
    db.refresh(Model)
    return Model



def get_user_mail(db:Session,  email:EmailStr):
    return db.query(model).filter(model.email==email).first()