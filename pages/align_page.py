from utils.logger import get_logger

logger = get_logger(__name__)

class AlignPage:
    def __init__(self, page, base_url="https://www.atlassian.com"):
        self.page = page
        self.url = f"{base_url}/software/jira/align"

    def navigate(self):
        logger.info(f"Navigating to Jira Align page: {self.url}")
        self.page.goto(self.url)
        self.page.wait_for_load_state("load")

    def get_body_text(self):
        logger.info("Retrieving Jira Align page body text")
        return self.page.locator("body").text_content()
