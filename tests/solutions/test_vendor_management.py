import pytest
from pages.vendor_management_page import VendorManagementPage
from utils.logger import get_logger

logger = get_logger(__name__)

@pytest.mark.solutions
def test_vendor_management_elements(page, base_url):
    logger.info("Running Solutions Test: Vendor Management page verification")
    vendor_page = VendorManagementPage(page, base_url)
    vendor_page.navigate()
    
    # Verify body text contains Vendor Portal / Vendor Management keywords
    body_text = vendor_page.get_body_text().lower()
    logger.info("Verifying Vendor Portal body keywords")
    assert "vendor" in body_text
    assert "portal" in body_text or "onboarding" in body_text
    
    # Verify onboarding section/text is present
    assert vendor_page.verify_onboarding_section_exists(), "Vendor Onboarding text should exist on the page"
