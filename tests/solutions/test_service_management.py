import pytest
from pages.service_management_page import ServiceManagementPage
from utils.logger import get_logger

logger = get_logger(__name__)

@pytest.mark.solutions
def test_service_management_elements(page, base_url):
    logger.info("Running Solutions Test: Jira Service Management page verification")
    jsm_page = ServiceManagementPage(page, base_url)
    jsm_page.navigate()
    
    # Verify body text contains relevant JSM keywords
    body_text = jsm_page.get_body_text().lower()
    logger.info("Verifying Jira Service Management body keywords")
    assert "jira" in body_text
    assert "service" in body_text or "itsm" in body_text
    
    # Verify onboarding/ITSM section is present
    assert jsm_page.verify_itsm_section_exists(), "Service/ITSM sections should exist on page"
