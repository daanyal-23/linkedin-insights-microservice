from beanie import Document
from typing import Optional
from datetime import datetime

class Comment(Document):
    post_id: str
    user_name: Optional[str]
    content: Optional[str]
    commented_at: Optional[datetime]

    class Settings:
        name = "comments"
