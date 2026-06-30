import pytest
from pages.trello_page import TrelloPage
from utils.logger import get_logger
from utils.url_validator import URLValidator

logger = get_logger(__name__)

@pytest.mark.source_to_pay  # keep standard marker or pricing marker
def test_trello_page(page, base_url):
    logger.info("Running Atlassian Test: Trello page verification")
    trello = TrelloPage(page, base_url)
    trello.navigate()
    
    URLValidator.assert_url_contains(page, "trello")
    
    body_text = trello.get_body_text().lower()
    logger.info("Verifying Trello page body contains relevant keywords")
    assert "trello" in body_text
    assert "manage" in body_text or "workflow" in body_text or "board" in body_text
