from locators.home_locators import HomeLocators
from pages.header_component import HeaderComponent
from pages.footer_component import FooterComponent
from utils.logger import get_logger
from utils.wait_utils import wait_for_element_visible

logger = get_logger(__name__)

class HomePage:
    def __init__(self, page, base_url="https://ient.io"):
        self.page = page
        self.base_url = base_url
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

    def click_book_a_demo(self):
        logger.info("Clicking Book a Demo CTA button on Homepage")
        self.page.locator(HomeLocators.BOOK_A_DEMO_BUTTON).first.click()
