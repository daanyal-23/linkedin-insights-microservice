import time
from selenium.webdriver.common.by import By
from app.scraper.base_scraper import BaseScraper

class LinkedInScraper(BaseScraper):

    def scrape_basic_page_info(self, page_id: str):
        url = f"https://www.linkedin.com/company/{page_id}/"
        self.driver.get(url)

        time.sleep(4)

        data = {}

        try:
            page_title = self.driver.title
            if "|" in page_title:
                data["name"] = page_title.split("|")[0].strip()
            else:
                data["name"] = page_title.strip()
        except:
            data["name"] = None

        try:
            spans = self.driver.find_elements(By.TAG_NAME, "span")
            followers_text = None

            for span in spans:
                text = span.text.lower()
                if "followers" in text:
                    followers_text = span.text
                    break

            data["followers"] = followers_text
        except:
            data["followers"] = None

        return data
    
    def scrape_recent_posts(self, page_id: str, limit: int = 10):
        url = f"https://www.linkedin.com/company/{page_id}/posts/"
        self.driver.get(url)

        time.sleep(5)

        posts = []

        try:
            elements = self.driver.find_elements(By.TAG_NAME, "p")

            for element in elements:
                text = element.text.strip()

                # basic filtering
                if not text:
                    continue
                if "linkedin" in text.lower():
                    continue
                if "cookie" in text.lower():
                    continue
                if len(text) < 40:
                    continue

                posts.append(text)

                if len(posts) >= limit:
                    break
        except:
            pass

        return posts



