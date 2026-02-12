from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from dependencies.database import get_db
from schema.post import CreatePost, PostResponse, PostResponsecreate
from auth.dependency import get_current_user
from entity.model import model
from service.user import (
    create_post_service,
    update_post_service,
    delete_post_service,
    get_my_posts_service,
    get_all_post_service
)

router = APIRouter()


@router.post("/", response_model=PostResponsecreate, status_code=status.HTTP_201_CREATED)
def create_new_post(
    post_data: CreatePost,
    db: Session = Depends(get_db),
    current_user: model = Depends(get_current_user)
):
    return create_post_service(
        db=db,
        post_data=post_data,
        current_user=current_user
    )


@router.put("/update/{post_id}",response_model=PostResponse)
def update_post(
    post_id: int,
    post_data: CreatePost,
    db: Session = Depends(get_db),
    current_user: model = Depends(get_current_user)
):
    return update_post_service(
        db=db,
        post_id=post_id,
        post_data=post_data,
        current_user=current_user
    )


@router.delete("/{post_id}",status_code=status.HTTP_200_OK)
def delete_post(
    post_id: int,
    db: Session = Depends(get_db),
    current_user: model = Depends(get_current_user)
):
    return delete_post_service(
        db=db,
        post_id=post_id,
        current_user=current_user
    )

@router.get("/post",response_model=list[PostResponse])
def get_my_posts(db: Session = Depends(get_db),current_user: model= Depends(get_current_user)):
    return get_my_posts_service(
        db=db,
        current_user=current_user
    )

@router.get("/all", response_model=list[PostResponse])
def get_all_post(db:Session = Depends(get_db)):
    return get_all_post_service(db=db)