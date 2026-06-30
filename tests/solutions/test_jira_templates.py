import pytest
from utils.logger import get_logger
from utils.url_validator import URLValidator

logger = get_logger(__name__)

@pytest.mark.solutions
def test_templates_page(page, base_url):
    logger.info("Running Solutions Test: Jira Templates page verification")
    target_url = f"{base_url}/software/jira/templates"
    page.goto(target_url)
    page.wait_for_load_state("load")
    
    URLValidator.assert_url_contains(page, "templates")
    
    body_text = page.locator("body").text_content().lower()
    logger.info("Verifying Jira Templates page body contains relevant keywords")
    assert "templates" in body_text or "jira" in body_text
