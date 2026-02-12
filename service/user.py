from sqlalchemy.orm import Session
from fastapi import Depends, HTTPException, status


from crud.like import get_like_count_by_post_id
from dependencies.database import get_db
from entity.post import post
from entity.like import Like
from entity.post import post
from crud.post import create_post, get_posts_by_user_id, get_all_post
from crud.comment import create_comment, get_comments_by_post_id, get_comment_count_by_post
from schema.post import CreatePost
from entity.post import post
from entity.model import model
from schema.user import UserCreate, UserLogin
from auth.security import verify_password, create_access_token
from crud.user import create_user, get_user_mail

def Register_User(db:Session, user_data: UserCreate):
    existing_user = get_user_mail(db, user_data.email)
    if existing_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="user already exist")
    return create_user(db=db, name=user_data.name, email = user_data.email, password=user_data.password)

def login_user(db:Session, user_data: UserLogin):
    user = get_user_mail(db, user_data.email)
    if not user:
        raise HTTPException(status_code=401, detail="invalid details")
    if not verify_password(user_data.password, user.password):
        raise HTTPException(status_code=401, detail= "invaild password")
    
    token = create_access_token({"sub":user.email})

    return {
        "access_token": token,
        "token_type": "Bearer"
    }

def create_post_service(
    db: Session,
    post_data: CreatePost,
    current_user: model
):
    return create_post(
        db=db,
        title=post_data.title,
        description=post_data.description,
        owner_id=current_user.id
    )


def update_post_service(
    db: Session,
    post_id: int,
    post_data: CreatePost,
    current_user: model
):
    db_post = db.query(post).filter(post.id == post_id).first()

    if not db_post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Post not found"
        )

    if db_post.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this post"
        )

    db_post.title = post_data.title
    db_post.description = post_data.description

    db.commit()
    db.refresh(db_post)
    return db_post


def delete_post_service(
    db: Session,
    post_id: int,
    current_user: model
):
    db_post = db.query(post).filter(post.id == post_id).first()

    if not db_post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Post not found"
        )

    if db_post.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to delete this post"
        )

    db.delete(db_post)
    db.commit()

    return {"message": "Post deleted successfully"}

def get_my_posts_service(
    db: Session,
    current_user: model
):
    return get_posts_by_user_id(
        db=db,
        user_id=current_user.id
    )
    
def get_all_post_service(db:Session):
    posts =  get_all_post(db=db)

    response = []
    
    for i in posts:
        like_count = get_like_count_by_post_id(db, i.id)
        comment_count = get_comment_count_by_post_id_service(i.id, db)

        response.append({
            "id": i.id,
            "title": i.title,
            "description": i.description,
            "comments": comment_count,
            "likes": like_count,
            "owner": i.owner,
            "created_at": i.created_at
        })
    return response

def create_comment_service(db:Session, description: str, post_id:int, current_user):
    db_post = db.query(post).filter(post.id == post_id).first()

    if not db_post:
        raise HTTPException(status_code=404, detail="post not found")
    return create_comment(db=db, description=description, user_id=current_user.id, post_id=post_id)


def get_comments_by_post_service(
    db: Session,
    post_id: int
):
    db_post = db.query(post).filter(post.id == post_id).first()

    if not db_post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Post not found")

    return get_comments_by_post_id(db=db, post_id=post_id)

def get_comment_count_by_post_id_service(post_id: int, db: Session = Depends(get_db)):
    return get_comment_count_by_post(db=db, post_id=post_id)


def toggle_like_service(db: Session, post_id: int, current_user):
    db_post = db.query(post).filter(post.id == post_id).first()
    if not db_post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Post not found"
        )
    existing_like = (
        db.query(Like)
        .filter(
            Like.post_id == post_id,
            Like.user_id == current_user.id
        )
        .first()
    )

    if existing_like:
        db.delete(existing_like)
        db.commit()
        return {"message": "Like removed"}
    else:
        new_like = Like(
            post_id=post_id,
            user_id=current_user.id
        )
        db.add(new_like)
        db.commit()
        db.refresh(new_like)
        return new_like
    

def get_like_count_service(db: Session, post_id: int):
    db_post = db.query(post).filter(post.id == post_id).first()

    if not db_post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Post not found"
        )

    count = get_like_count_by_post_id(db=db, post_id=post_id)

    return {
        "post_id": post_id,
        "like_count": count
    }