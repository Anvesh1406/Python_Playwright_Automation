from locators.menu_locators import MenuLocators
from utils.logger import get_logger

logger = get_logger(__name__)

class HeaderComponent:
    def __init__(self, page):
        self.page = page
        
    def verify_logo_visible(self):
        logger.info("Verifying site logo visibility in header")
        logo = self.page.locator(MenuLocators.LOGO).first
        logo.wait_for(state="visible", timeout=10000)
        return logo.is_visible()
        
    def click_logo(self):
        logger.info("Clicking logo to navigate to homepage")
        self.page.locator(MenuLocators.LOGO).first.click()

    def navigate_to_platform(self):
        logger.info("Navigating to Platform page via header link")
        self.page.locator(MenuLocators.NAV_PLATFORM).first.click()

    def navigate_to_pricing(self):
        logger.info("Navigating to Pricing page via header link")
        self.page.locator(MenuLocators.NAV_PRICING).first.click()

    def navigate_to_templates(self):
        logger.info("Navigating to Templates via header link")
        self.page.locator(MenuLocators.NAV_TEMPLATES).first.click()

    def navigate_to_guides(self):
        logger.info("Navigating to Guides via header link")
        self.page.locator(MenuLocators.NAV_GUIDES).first.click()

    def navigate_to_contact_us(self):
        logger.info("Navigating to Contact Us via header link")
        self.page.locator(MenuLocators.NAV_CONTACT_US).first.click()

    def hover_solutions_dropdown(self):
        logger.info("Hovering on Solutions dropdown menu")
        self.page.locator(MenuLocators.NAV_SOLUTIONS).first.hover()
        self.page.wait_for_timeout(500) # Small pause for transitions

    def click_solutions_sub_menu(self, selector):
        self.hover_solutions_dropdown()
        logger.info(f"Clicking sub-menu solution selector: {selector}")
        self.page.locator(selector).first.click()
