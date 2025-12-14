import os
from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
from app.models.page import Page
from app.models.post import Post
from app.models.comment import Comment
from app.models.employee import Employee

client = None

async def init_db():
    global client

    mongo_uri = os.getenv("MONGODB_URI")
    db_name = os.getenv("MONGODB_DB_NAME")
    client = AsyncIOMotorClient(mongo_uri)
    database = client[db_name]

    await init_beanie(
        database=database,
        document_models=[
            Page,
            Post,
            Comment,
            Employee
        ]
    )
