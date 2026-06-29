import pytest
from utils.logger import get_logger
from utils.url_validator import URLValidator

logger = get_logger(__name__)

@pytest.mark.source_to_pay
def test_invoice_page_verification(page, base_url):
    logger.info("Running Source to Pay Test: Invoice page verification")
    target_url = f"{base_url}/solutions/vendor-portal/invoice/"
    page.goto(target_url)
    page.wait_for_load_state("load")
    
    URLValidator.assert_url_contains(page, "invoice")
    
    body_text = page.locator("body").text_content().lower()
    logger.info("Verifying Invoice page body contains relevant keywords")
    assert "invoice" in body_text
