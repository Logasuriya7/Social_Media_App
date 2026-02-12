from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from sqlalchemy.orm import Session

from entity.model import model
from entity.database import sessionlocal
from auth.security import SECRET_KEY, ALGORITHM
from dependencies.database import get_db

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


def get_current_user( token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email : str = payload.get("sub")

        if email is None:
            raise HTTPException(status_code=404, detail="incalid token")
    
        user = db.query(model).filter(model.email == email).first()

        if not user:
            raise HTTPException(status_code=404, detail="user not found")
        return user

    except JWTError:
        raise HTTPException(status_code=401, detail="token invalid or expried")
    