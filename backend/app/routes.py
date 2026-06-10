from fastapi import APIRouter, HTTPException
from schemas import PostCreate

router = APIRouter()

posts = []
current_id = 1

@router.get("/posts")
def get_posts():
    return posts

@router.post("/posts", status_code=201)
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

@router.delete("/posts/{post_id}")
def delete_post(post_id: int):
    for post in posts:
        if post["id"] == post_id:
            posts.remove(post)
            return {"message": "Post deleted"}

    raise HTTPException(
        status_code=404,
        detail="Post not found"
    )