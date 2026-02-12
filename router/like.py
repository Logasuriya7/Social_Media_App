from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session


from dependencies.database import get_db
from service.user import get_like_count_service
from dependencies.database import get_db
from auth.dependency import get_current_user
from entity.model import model
from service.user import toggle_like_service
from schema.like import LikeResponse

router = APIRouter()


@router.post("/{post_id}")
def toggle_like(
    post_id: int,
    db: Session = Depends(get_db),
    current_user: model = Depends(get_current_user)
):
    return toggle_like_service(
        db=db,
        post_id=post_id,
        current_user=current_user
    )



@router.get("/{post_id}/count")
def get_like_count(
    post_id: int,
    db: Session = Depends(get_db)
):
    return get_like_count_service(db=db, post_id=post_id)