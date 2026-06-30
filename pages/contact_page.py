from locators.contact_locators import ContactLocators
from utils.logger import get_logger
from utils.wait_utils import wait_for_element_visible

logger = get_logger(__name__)

class ContactPage:
    def __init__(self, page, base_url="https://www.atlassian.com"):
        self.page = page
        self.url = f"{base_url}/enterprise/contact"

    def navigate(self):
        logger.info(f"Navigating to Contact Page: {self.url}")
        self.page.goto(self.url)
        self.page.wait_for_load_state("load")

    def fill_form(self, first_name, last_name, email, company, job_title, description=None):
        logger.info(f"Filling contact form for: Name={first_name} {last_name}, Email={email}")
        
        self.page.locator(ContactLocators.FIRST_NAME_INPUT).first.fill(first_name)
        self.page.locator(ContactLocators.LAST_NAME_INPUT).first.fill(last_name)
        self.page.locator(ContactLocators.EMAIL_INPUT).first.fill(email)
        self.page.locator(ContactLocators.COMPANY_INPUT).first.fill(company)
        self.page.locator(ContactLocators.TITLE_INPUT).first.fill(job_title)
        
        if description:
            self.page.locator(ContactLocators.MESSAGE_INPUT).first.fill(description)

    def submit_form(self):
        logger.info("Submitting contact form")
        self.page.locator(ContactLocators.SUBMIT_BUTTON).first.click()

    def get_field_error_message(self, error_selector):
        error_element = wait_for_element_visible(self.page, error_selector)
        return error_element.text_content()

    def get_success_message(self):
        success_element = wait_for_element_visible(self.page, ContactLocators.SUCCESS_CONFIRMATION)
        return success_element.text_content()
