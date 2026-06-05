from contextlib import asynccontextmanager
from fastapi import FastAPI
from routes.post import router as post_router
from database import database
from config import config


@asynccontextmanager
async def lifespan(app: FastAPI):
    await database.connect()
    yield
    await database.disconnect()


app = FastAPI(
    lifespan=lifespan,
    title=config.APP_NAME,
    description=config.APP_DESCRIPTION,
    debug=config.DEBUG,
)

app.include_router(post_router, prefix="/posts", tags=["posts"])
