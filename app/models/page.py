from beanie import Document
from typing import Optional, List
from datetime import datetime


class Page(Document):
    page_id: str
    name: Optional[str] = None
    description: Optional[str] = None
    industry: Optional[str] = None
    website: Optional[str] = None
    profile_pic_url: Optional[str] = None
    followers: Optional[str] = None
    specialties: Optional[List[str]] = []
    last_scraped_at: Optional[datetime] = None

    class Settings:
        name = "pages"
