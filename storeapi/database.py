from databases import Database
from sqlalchemy import (
    MetaData,
    Table,
    Column,
    Integer,
    String,
    ForeignKey,
    create_engine,
)
from config import config

metadata = MetaData()

post_table = Table(
    "posts",
    metadata,
    Column(name="id", type_=Integer, primary_key=True, autoincrement="auto"),
    Column(name="body", type_=String, nullable=False),
)

user_table = Table(
    "users",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("email", String, unique=True),
    Column("password", String),
)

comment_table = Table(
    "comments",
    metadata,
    Column(name="id", type_=Integer, primary_key=True, autoincrement="auto"),
    Column(
        "post_id",
        ForeignKey("posts.id"),
    ),
    Column(
        "body",
        String,
    ),
)

engine = create_engine(config.DATABASE_URL, connect_args={"check_same_thread": False})

metadata.create_all(engine)
database = Database(config.DATABASE_URL, force_rollback=config.DB_FORCE_ROLL_BACK)
