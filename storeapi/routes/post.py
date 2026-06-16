import logging

from fastapi import APIRouter, HTTPException
from models.post import UserPost, UserPostIn, Comment, CommentIn
from database import post_table, comment_table, database

router = APIRouter()

logger = logging.getLogger(__name__)


async def find_post(post_id: int) -> UserPost | None:
    query = post_table.select().where(post_table.c.id == post_id)
    return await database.fetch_one(query)


@router.get("/", response_model=list[UserPost])
async def get_posts():

    logger.info("Getting all posts!")

    query = post_table.select()

    logger.debug(query)

    return await database.fetch_all(query)


@router.post("/", response_model=UserPost)
async def create_post(post: UserPostIn):
    post_dump = post.model_dump()
    print("post_dump", post_dump)
    query = post_table.insert().values(**post_dump)
    last_record_id = await database.execute(query)
    return {**post_dump, "id": last_record_id}


@router.post("/{post_id}/comment", response_model=Comment)
async def create_comment(post_id: int, comment: CommentIn):
    post = await find_post(post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    comment_dump = comment.model_dump()
    comment_dump["post_id"] = post_id
    query = comment_table.insert().values(**comment_dump)
    last_record_id = await database.execute(query)
    return {**comment_dump, "id": last_record_id}


@router.get("/{post_id}/comment", response_model=list[Comment])
async def get_comments(post_id: int):
    post = await find_post(post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    query = comment_table.select().where(comment_table.c.post_id == post_id)
    return await database.fetch_all(query)
