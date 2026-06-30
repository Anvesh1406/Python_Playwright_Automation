from utils.logger import get_logger

logger = get_logger(__name__)

class ServiceManagementPage:
    def __init__(self, page, base_url="https://www.atlassian.com"):
        self.page = page
        self.url = f"{base_url}/software/jira/service-management"

    def navigate(self):
        logger.info(f"Navigating to Jira Service Management page: {self.url}")
        self.page.goto(self.url)
        self.page.wait_for_load_state("load")

    def get_body_text(self):
        logger.info("Retrieving Jira Service Management page body text")
        return self.page.locator("body").text_content()

    def verify_itsm_section_exists(self):
        logger.info("Verifying if ITSM / service management text exists on page")
        body_text = self.get_body_text().lower()
        return "service" in body_text or "itsm" in body_text or "support" in body_text
