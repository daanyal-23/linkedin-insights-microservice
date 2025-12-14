from beanie import Document
from typing import Optional

class Employee(Document):
    page_id: str
    name: Optional[str]
    designation: Optional[str]
    linkedin_url: Optional[str]

    class Settings:
        name = "employees"
