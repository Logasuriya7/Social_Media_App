from fastapi import FastAPI
from router import auth
from router import post
from router import comment
from router import like
from entity.database import engine, Base


app = FastAPI(title = "Social media")

app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(post.router, prefix="/posts", tags=["Post"])
app.include_router(comment.router, prefix="/comment", tags=["Comment"])
app.include_router(like.router, prefix="/likes", tags=["Like"])

Base.metadata.create_all(bind=engine)

