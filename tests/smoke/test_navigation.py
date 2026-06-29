import pytest
from pages.home_page import HomePage
from utils.logger import get_logger
from utils.url_validator import URLValidator

logger = get_logger(__name__)

@pytest.mark.smoke
def test_header_navigation_links(page, base_url):
    logger.info("Running Smoke Test: Header navigation links")
    home = HomePage(page, base_url)
    home.navigate()
    
    # Verify logo is visible
    assert home.header.verify_logo_visible(), "Logo should be visible in the header"
    
    # Click Contact Us page link
    home.header.navigate_to_contact_us()
    URLValidator.assert_url_contains(page, "/contact/")
    
    # Click back to homepage via logo
    home.header.click_logo()
    URLValidator.assert_exact_url(page, f"{base_url}/")
    
    # Navigate to Platform page
    home.header.navigate_to_platform()
    URLValidator.assert_url_contains(page, "/app-builder/")
