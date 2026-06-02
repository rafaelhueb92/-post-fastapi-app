from fastapi import APIRouter, HTTPException
from models.post import UserPost, UserPostIn, Comment, CommentIn

post_table = []
comment_table = []

router = APIRouter()


def find_post(post_id: int) -> UserPost | None:
    for post in post_table:
        if post.id == post_id:
            return post
    return None


@router.get("/", response_model=list[UserPost])
async def get_posts():
    return post_table


@router.post("/", response_model=UserPost)
async def create_post(post: UserPostIn):
    post_id = len(post_table) + 1
    new_post = UserPost(id=post_id, **post.model_dump())
    post_table.append(new_post)
    return new_post


@router.post("/{post_id}/comment", response_model=Comment)
async def create_comment(post_id: int, comment: CommentIn):
    post = find_post(post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    comment_id = len(comment_table) + 1
    new_comment = Comment(id=comment_id, **comment.model_dump())
    comment_table.append(new_comment)
    return new_comment


@router.get("/{post_id}/comment", response_model=list[Comment])
async def get_comments(post_id: int):
    post = find_post(post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    return [comment for comment in comment_table if comment.post_id == post_id]
