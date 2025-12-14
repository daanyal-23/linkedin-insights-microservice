from datetime import datetime

from app.models.page import Page
from app.scraper.linkedin_scraper import LinkedInScraper


async def get_or_create_page(page_id: str):
    # check if page already exists
    existing_page = await Page.find_one(Page.page_id == page_id)
    if existing_page:
        return existing_page

    # scrape if not found
    scraper = LinkedInScraper()
    scraped_data = scraper.scrape_basic_page_info(page_id)
    scraper.close()

    page = Page(
        page_id=page_id,
        name=scraped_data.get("name"),
        followers=None,  # followers may be null
        last_scraped_at=datetime.utcnow()
    )

    await page.insert()
    return page
