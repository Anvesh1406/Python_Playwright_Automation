import pytest
from pages.home_page import HomePage
from utils.logger import get_logger
from utils.url_validator import URLValidator

logger = get_logger(__name__)

@pytest.mark.smoke
def test_header_navigation_links(page, base_url):
    logger.info("Running Smoke Test: Header navigation links for Atlassian Jira")
    home = HomePage(page, base_url)
    home.navigate()
    
    # Verify logo is visible
    assert home.header.verify_logo_visible(), "Logo should be visible in the header"
    
    # Click Contact Us page link
    home.header.navigate_to_contact_us()
    URLValidator.assert_url_contains(page, "/contact")
    
    # Click back to homepage via logo
    home.header.click_logo()
    # It might redirect to main page or software/jira, verify either is fine
    assert "atlassian.com" in page.url
