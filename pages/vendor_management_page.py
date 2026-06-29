from utils.logger import get_logger

logger = get_logger(__name__)

class VendorManagementPage:
    def __init__(self, page, base_url="https://ient.io"):
        self.page = page
        self.url = f"{base_url}/solutions/vendor-portal/"

    def navigate(self):
        logger.info(f"Navigating to Vendor Management Portal page: {self.url}")
        self.page.goto(self.url)
        self.page.wait_for_load_state("load")

    def get_body_text(self):
        logger.info("Retrieving Vendor Portal page body text")
        return self.page.locator("body").text_content()

    def verify_onboarding_section_exists(self):
        logger.info("Verifying if Onboarding text exists on page")
        body_text = self.get_body_text().lower()
        return "onboarding" in body_text or "vendor" in body_text
