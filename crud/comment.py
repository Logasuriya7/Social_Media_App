from sqlalchemy import func
from sqlalchemy.orm import Session
from entity.comment import comment

def create_comment(db: Session, description: str, user_id: int, post_id: int):
    Comment = comment(
        description=description,
        user_id=user_id,
        post_id=post_id
    )
    db.add(Comment)
    db.commit()
    db.refresh(Comment)
    return Comment

def get_comments_by_post_id(db: Session, post_id: int):
    return (db.query(comment).filter(comment.post_id == post_id).order_by(comment.created_at.desc()).all())

def get_comment_count_by_post(db:Session,  post_id:  int):
    return (db.query(func.count(comment.id)).filter(comment.post_id == post_id).scalar())