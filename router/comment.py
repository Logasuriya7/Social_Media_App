from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from entity.model import model
from dependencies.database import get_db
from auth.dependency import get_current_user
from service.user import create_comment_service, get_comments_by_post_service
from schema.comment import CommentResponse, CommentCreate
router = APIRouter()

@router.post("/{post_id}/comments", status_code=201)
def create_comment_controller(post_id: int,comment_data: CommentCreate,db: Session = Depends(get_db),current_user: model = Depends(get_current_user)):
    return create_comment_service(db=db, description=comment_data.description, post_id=post_id, current_user=current_user)



@router.get("/{post_id}/view_comments",response_model=list[CommentResponse])
def get_comments_by_post(post_id: int, db: Session = Depends(get_db)):
    return get_comments_by_post_service(db=db,post_id=post_id)
