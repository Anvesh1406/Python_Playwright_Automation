import pytest
from utils.logger import get_logger
from pages.home_page import HomePage
from pages.contact_page import ContactPage
from pages.service_management_page import ServiceManagementPage

logger = get_logger(__name__)

@pytest.mark.regression
def test_mobile_responsive_layout(page, base_url):
    logger.info("Running Regression: Verifying mobile responsive layout (iPhone 12 viewport) for Jira")
    
    # Configure viewport size to mobile
    page.set_viewport_size({"width": 390, "height": 844})
    
    home = HomePage(page, base_url)
    home.navigate()
    
    # Verify hero heading is visible
    hero_text = home.get_hero_heading_text()
    assert len(hero_text) > 0, "Hero text should load on mobile viewport"
    
    # Check that header component logo is visible
    assert home.header.verify_logo_visible()

@pytest.mark.regression
def test_console_logs_monitoring(page, base_url):
    logger.info("Running Regression: Monitoring console errors on home and contact pages")
    
    console_errors = []
    page.on("console", lambda msg: console_errors.append(msg.text) if msg.type == "error" else None)
    
    home = HomePage(page, base_url)
    home.navigate()
    
    contact = ContactPage(page, base_url)
    contact.navigate()
    
    logger.info(f"Detected {len(console_errors)} console errors during session navigation.")
    for err in console_errors:
        logger.warning(f"Console Error: {err}")

@pytest.mark.regression
def test_multi_page_sanity_check(page, base_url):
    logger.info("Running Regression: Checking multiple Atlassian pages sequentially")
    
    urls = [
        f"{base_url}/software/jira",
        f"{base_url}/software/jira/product-discovery",
        f"{base_url}/software/jira/service-management",
        f"{base_url}/software/jira/align",
        f"{base_url}/software/confluence",
        f"{base_url}/software/trello",
        f"{base_url}/software/bitbucket",
        f"{base_url}/software/jira/templates",
        f"{base_url}/software/jira/pricing",
        f"{base_url}/enterprise/contact"
    ]
    
    for url in urls:
        logger.info(f"Sanity checking page: {url}")
        response = page.goto(url)
        page.wait_for_load_state("load")
        
        # Verify HTTP status is 200 (if response is not None)
        if response:
            logger.info(f"Page {url} returned HTTP status: {response.status}")
            assert response.status == 200, f"Page {url} failed with status code {response.status}"
        else:
            logger.warning(f"No response received for: {url}")
