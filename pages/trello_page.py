from utils.logger import get_logger

logger = get_logger(__name__)

class TrelloPage:
    def __init__(self, page, base_url="https://www.atlassian.com"):
        self.page = page
        self.url = f"{base_url}/software/trello"

    def navigate(self):
        logger.info(f"Navigating to Trello page: {self.url}")
        self.page.goto(self.url)
        self.page.wait_for_load_state("load")

    def get_body_text(self):
        logger.info("Retrieving Trello page body text")
        return self.page.locator("body").text_content()
