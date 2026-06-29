import pytest
from pages.rfq_page import RfqPage
from utils.logger import get_logger
from utils.url_validator import URLValidator

logger = get_logger(__name__)

@pytest.mark.source_to_pay
def test_rfq_page_verification(page, base_url):
    logger.info("Running Source to Pay Test: RFQ page verification")
    rfq = RfqPage(page, base_url)
    rfq.navigate()
    
    URLValidator.assert_url_contains(page, "request-for-quotation")
    
    body_text = rfq.get_body_text().lower()
    logger.info("Verifying RFQ page body contains relevant keywords")
    assert "quotation" in body_text or "rfq" in body_text or "request" in body_text
