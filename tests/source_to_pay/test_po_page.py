import pytest
from pages.po_page import PoPage
from utils.logger import get_logger
from utils.url_validator import URLValidator

logger = get_logger(__name__)

@pytest.mark.source_to_pay
def test_po_page_verification(page, base_url):
    logger.info("Running Source to Pay Test: Purchase Order page verification")
    po = PoPage(page, base_url)
    po.navigate()
    
    URLValidator.assert_url_contains(page, "purchase-order-to-invoice")
    
    body_text = po.get_body_text().lower()
    logger.info("Verifying PO page body contains relevant keywords")
    assert "purchase" in body_text or "order" in body_text or "po" in body_text
