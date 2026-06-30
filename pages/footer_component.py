from locators.menu_locators import MenuLocators
from utils.logger import get_logger
from utils.wait_utils import wait_for_element_visible

logger = get_logger(__name__)

class FooterComponent:
    def __init__(self, page):
        self.page = page

    def verify_footer_visible(self):
        logger.info("Verifying footer visibility")
        footer = wait_for_element_visible(self.page, MenuLocators.FOOTER_CONTAINER)
        return footer.is_visible()

    def click_privacy_policy(self):
        logger.info("Clicking Privacy Policy footer link")
        self.page.locator(MenuLocators.FOOTER_PRIVACY).first.click()

    def click_terms_and_conditions(self):
        logger.info("Clicking Terms and Conditions footer link")
        self.page.locator(MenuLocators.FOOTER_TERMS).first.click()

    def get_copyright_text(self):
        logger.info("Reading copyright statement text from footer")
        return self.page.locator(MenuLocators.FOOTER_COPYRIGHT).first.text_content()
