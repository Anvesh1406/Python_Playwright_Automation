from locators.contact_locators import ContactLocators
from utils.logger import get_logger
from utils.wait_utils import wait_for_element_visible

logger = get_logger(__name__)

class ContactPage:
    def __init__(self, page, base_url="https://ient.io"):
        self.page = page
        self.url = f"{base_url}/contact/"

    def navigate(self):
        logger.info(f"Navigating to Contact Page: {self.url}")
        self.page.goto(self.url)
        self.page.wait_for_load_state("load")

    def fill_form(self, name, email, mobile, city=None, message=None):
        logger.info(f"Filling contact form for: Name={name}, Email={email}")
        
        # We target the first visible contact form
        self.page.locator(ContactLocators.FULL_NAME_INPUT).first.fill(name)
        self.page.locator(ContactLocators.EMAIL_INPUT).first.fill(email)
        self.page.locator(ContactLocators.MOBILE_INPUT).first.fill(str(mobile))
        
        if city:
            self.page.locator(ContactLocators.CITY_INPUT).first.fill(city)
        if message:
            self.page.locator(ContactLocators.MESSAGE_INPUT).first.fill(message)

    def submit_form(self):
        logger.info("Submitting contact form")
        self.page.locator(ContactLocators.SUBMIT_BUTTON).first.click()

    def get_field_error_message(self, error_selector):
        error_element = wait_for_element_visible(self.page, error_selector)
        return error_element.text_content()

    def get_success_message(self):
        success_element = wait_for_element_visible(self.page, ContactLocators.SUCCESS_CONFIRMATION)
        return success_element.text_content()
