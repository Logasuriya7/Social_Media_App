from sqlalchemy.orm import Session, joinedload
from entity.post import post

def create_post(db:Session, title:str, description:str, owner_id:int):
    Post = post(
        title = title,
        description = description,
        owner_id = owner_id
    )
    db.add(Post)
    db.commit()
    db.refresh(Post)
    return Post

def get_posts_by_user_id(db: Session, user_id: int):
    return (db.query(post).options(joinedload(post.owner)).filter(post.owner_id == user_id).order_by(post.created_at.desc()).all())

def get_all_post(db: Session):
    return (db.query(post).options(joinedload(post.owner)).order_by(post.created_at.desc()).all())
