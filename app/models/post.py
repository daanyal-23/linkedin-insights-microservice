from beanie import Document
from typing import Optional
from datetime import datetime


class Post(Document):
    page_id: str
    content: Optional[str] = None
    likes: Optional[int] = None
    comments_count: Optional[int] = None
    posted_at: Optional[datetime] = None

    class Settings:
        name = "posts"
