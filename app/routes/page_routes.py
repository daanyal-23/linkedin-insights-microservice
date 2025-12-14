from fastapi import APIRouter

from app.services.page_service import get_or_create_page

router = APIRouter(prefix="/pages", tags=["Pages"])


@router.get("/{page_id}")
async def get_page(page_id: str):
    page = await get_or_create_page(page_id)

    return {
        "page_id": page.page_id,
        "name": page.name,
        "followers": page.followers,
        "last_scraped_at": page.last_scraped_at
    }
