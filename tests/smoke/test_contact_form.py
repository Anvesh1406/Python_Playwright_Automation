import json
import os
import pytest
from pages.contact_page import ContactPage
from locators.contact_locators import ContactLocators
from utils.logger import get_logger

logger = get_logger(__name__)

def load_contact_test_data():
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    data_file = os.path.join(base_dir, "data", "contact_data.json")
    with open(data_file, 'r', encoding='utf-8') as f:
        return json.load(f)

@pytest.mark.smoke
def test_contact_form_validation_errors(page, base_url):
    logger.info("Running Smoke Test: Atlassian Enterprise Contact form validations")
    contact_data = load_contact_test_data()
    
    contact = ContactPage(page, base_url)
    contact.navigate()
    
    # Attempt to submit empty form to trigger validation errors
    missing_data = contact_data["missing_required_submission"]
    contact.fill_form(
        first_name=missing_data["firstName"],
        last_name=missing_data["lastName"],
        email=missing_data["email"],
        company=missing_data["company"],
        job_title=missing_data["title"],
        description=missing_data["description"]
    )
    contact.submit_form()
    
    # Verify validation messages for required fields are displayed
    first_name_err = contact.get_field_error_message(ContactLocators.REQUIRED_FIRST_NAME_ERROR)
    last_name_err = contact.get_field_error_message(ContactLocators.REQUIRED_LAST_NAME_ERROR)
    email_err = contact.get_field_error_message(ContactLocators.REQUIRED_EMAIL_ERROR)
    company_err = contact.get_field_error_message(ContactLocators.REQUIRED_COMPANY_ERROR)
    title_err = contact.get_field_error_message(ContactLocators.REQUIRED_TITLE_ERROR)
    
    logger.info(f"First Name error text: '{first_name_err}'")
    logger.info(f"Last Name error text: '{last_name_err}'")
    logger.info(f"Email error text: '{email_err}'")
    logger.info(f"Company error text: '{company_err}'")
    logger.info(f"Job Title error text: '{title_err}'")
    
    assert "required" in first_name_err.lower()
    assert "required" in last_name_err.lower()
    assert "required" in email_err.lower() or "valid" in email_err.lower()
    assert "required" in company_err.lower()
    assert "required" in title_err.lower()
