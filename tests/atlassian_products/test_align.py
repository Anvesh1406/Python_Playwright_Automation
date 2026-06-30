import pytest
from pages.align_page import AlignPage
from utils.logger import get_logger
from utils.url_validator import URLValidator

logger = get_logger(__name__)

@pytest.mark.source_to_pay
def test_align_page(page, base_url):
    logger.info("Running Atlassian Test: Jira Align page verification")
    align = AlignPage(page, base_url)
    align.navigate()
    
    URLValidator.assert_url_contains(page, "align")
    
    body_text = align.get_body_text().lower()
    logger.info("Verifying Jira Align page body contains relevant keywords")
    assert "align" in body_text
    assert "enterprise" in body_text or "portfolio" in body_text or "execution" in body_text
