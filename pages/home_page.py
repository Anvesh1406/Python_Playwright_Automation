from locators.home_locators import HomeLocators
from pages.header_component import HeaderComponent
from pages.footer_component import FooterComponent
from utils.logger import get_logger

logger = get_logger(__name__)

class HomePage:
    def __init__(self, page, base_url="https://www.atlassian.com"):
        self.page = page
        self.base_url = f"{base_url}/software/jira"
        self.header = HeaderComponent(page)
        self.footer = FooterComponent(page)

    def navigate(self):
        logger.info(f"Navigating to Homepage: {self.base_url}")
        self.page.goto(self.base_url)
        self.page.wait_for_load_state("load")

    def get_title(self):
        return self.page.title()

    def get_hero_heading_text(self):
        heading = self.page.locator(HomeLocators.HERO_HEADING).first
        heading.wait_for(state="visible", timeout=10000)
        return heading.text_content()

    def click_get_it_free(self):
        logger.info("Clicking Get it free CTA button on Homepage")
        self.page.locator(HomeLocators.GET_IT_FREE_BUTTON).first.click()
