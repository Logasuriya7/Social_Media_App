from sqlalchemy.orm import Session
from sqlalchemy import func
from entity.like import Like


def get_like_count_by_post_id(db: Session, post_id: int) -> int:
    return (db.query(func.count(Like.id)).filter(Like.post_id == post_id).scalar())
