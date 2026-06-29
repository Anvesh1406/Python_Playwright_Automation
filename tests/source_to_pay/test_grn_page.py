import pytest
from pages.grn_page import GrnPage
from utils.logger import get_logger
from utils.url_validator import URLValidator

logger = get_logger(__name__)

@pytest.mark.source_to_pay
def test_grn_page_verification(page, base_url):
    logger.info("Running Source to Pay Test: Goods Receipt Note page verification")
    grn = GrnPage(page, base_url)
    grn.navigate()
    
    URLValidator.assert_url_contains(page, "goods-receipt-note")
    
    body_text = grn.get_body_text().lower()
    logger.info("Verifying GRN page body contains relevant keywords")
    assert "goods" in body_text or "receipt" in body_text or "note" in body_text or "grn" in body_text or "vendor" in body_text
