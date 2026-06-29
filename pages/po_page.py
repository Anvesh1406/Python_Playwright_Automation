from utils.logger import get_logger

logger = get_logger(__name__)

class PoPage:
    def __init__(self, page, base_url="https://ient.io"):
        self.page = page
        self.url = f"{base_url}/solutions/vendor-portal/purchase-order-to-invoice/"

    def navigate(self):
        logger.info(f"Navigating to Purchase Order page: {self.url}")
        self.page.goto(self.url)
        self.page.wait_for_load_state("load")

    def get_body_text(self):
        logger.info("Retrieving PO page body text")
        return self.page.locator("body").text_content()
