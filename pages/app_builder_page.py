from utils.logger import get_logger

logger = get_logger(__name__)

class AppBuilderPage:
    def __init__(self, page, base_url="https://ient.io"):
        self.page = page
        self.url = f"{base_url}/app-builder/"

    def navigate(self):
        logger.info(f"Navigating to App Builder page: {self.url}")
        self.page.goto(self.url)
        self.page.wait_for_load_state("load")

    def get_body_text(self):
        logger.info("Retrieving App Builder page body text")
        return self.page.locator("body").text_content()
