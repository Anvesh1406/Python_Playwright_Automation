import pytest
from pages.confluence_page import ConfluencePage
from utils.logger import get_logger
from utils.url_validator import URLValidator

logger = get_logger(__name__)

@pytest.mark.source_to_pay
def test_confluence_page(page, base_url):
    logger.info("Running Atlassian Test: Confluence page verification")
    confluence = ConfluencePage(page, base_url)
    confluence.navigate()
    
    URLValidator.assert_url_contains(page, "confluence")
    
    body_text = confluence.get_body_text().lower()
    logger.info("Verifying Confluence page body contains relevant keywords")
    assert "confluence" in body_text
    assert "collaboration" in body_text or "workspace" in body_text or "remote" in body_text
