from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class PostCreate(BaseModel):
    title: str
    body: str

posts = []
current_id = 1

@app.get("/posts")
def get_posts():
    return posts

@app.post("/posts", status_code=201)
def create_post(post: PostCreate):
    global current_id

    new_post = {
        "id": current_id,
        "title": post.title,
        "body": post.body
    }

    posts.append(new_post)
    current_id += 1

    return new_post

@app.delete("/posts/{post_id}")
def delete_post(post_id: int):
    for post in posts:
        if post["id"] == post_id:
            posts.remove(post)
            return {"message": "Post deleted"}

    raise HTTPException(
        status_code=404,
        detail="Post not found"
    )