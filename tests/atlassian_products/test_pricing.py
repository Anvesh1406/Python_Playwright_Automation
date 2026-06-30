import pytest
from utils.logger import get_logger
from utils.url_validator import URLValidator

logger = get_logger(__name__)

@pytest.mark.source_to_pay
def test_pricing_page(page, base_url):
    logger.info("Running Atlassian Test: Jira Pricing page verification")
    target_url = f"{base_url}/software/jira/pricing"
    page.goto(target_url)
    page.wait_for_load_state("load")
    
    URLValidator.assert_url_contains(page, "pricing")
    
    body_text = page.locator("body").text_content().lower()
    logger.info("Verifying Jira Pricing page body contains relevant keywords")
    assert "pricing" in body_text or "plans" in body_text or "free" in body_text
