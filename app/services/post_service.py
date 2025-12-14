from app.models.post import Post
from app.scraper.linkedin_scraper import LinkedInScraper


async def get_posts_for_page(page_id: str, limit: int = 10):
    existing_posts = await Post.find(Post.page_id == page_id).to_list()
    if existing_posts:
        print("Serving posts from MongoDB")
        return existing_posts[:limit]

    print("Scraping posts via Selenium")

    scraper = LinkedInScraper()
    scraped_posts = scraper.scrape_recent_posts(page_id, limit)
    scraper.close()

    print("Scraped posts count:", len(scraped_posts))

    posts = []
    for text in scraped_posts:
        post = Post(page_id=page_id, content=text)
        await post.insert()
        posts.append(post)

    return posts

