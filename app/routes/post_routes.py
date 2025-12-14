from fastapi import APIRouter, Query

from app.services.post_service import get_posts_for_page

router = APIRouter(
    prefix="/pages",
    tags=["Posts"]
)


@router.get("/{page_id}/posts")
async def get_posts(
    page_id: str,
    limit: int = Query(10, ge=1, le=25)
):
    posts = await get_posts_for_page(page_id, limit)

    return [
        {
            "content": post.content,
            "page_id": post.page_id
        }
        for post in posts
    ]
