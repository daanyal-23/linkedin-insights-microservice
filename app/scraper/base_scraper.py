from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

class BaseScraper:
    def __init__(self):
        chrome_options = Options()
        chrome_options.add_argument("--start-maximized")

        service = Service("chromedriver.exe")
        self.driver = webdriver.Chrome(
            service=service,
            options=chrome_options
        )

    def close(self):
        if self.driver:
            self.driver.quit()
