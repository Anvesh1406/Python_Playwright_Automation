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
    logger.info("Running Smoke Test: Contact form validations")
    contact_data = load_contact_test_data()
    
    contact = ContactPage(page, base_url)
    contact.navigate()
    
    # Attempt to submit empty form to trigger validation errors
    missing_data = contact_data["missing_required_submission"]
    contact.fill_form(
        name=missing_data["name"],
        email=missing_data["email"],
        mobile=missing_data["mobile"],
        city=missing_data["city"],
        message=missing_data["message"]
    )
    contact.submit_form()
    
    # Verify validation messages for required fields
    name_error = contact.get_field_error_message(ContactLocators.REQUIRED_NAME_ERROR)
    email_error = contact.get_field_error_message(ContactLocators.REQUIRED_EMAIL_ERROR)
    mobile_error = contact.get_field_error_message(ContactLocators.REQUIRED_MOBILE_ERROR)
    
    logger.info(f"Verified Name Validation Message: '{name_error}'")
    logger.info(f"Verified Email Validation Message: '{email_error}'")
    logger.info(f"Verified Mobile Validation Message: '{mobile_error}'")
    
    assert "required" in name_error.lower()
    assert "required" in email_error.lower()
    assert "required" in mobile_error.lower()
