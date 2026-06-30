import pytest
from pages.product_discovery_page import ProductDiscoveryPage
from utils.logger import get_logger
from utils.url_validator import URLValidator

logger = get_logger(__name__)

@pytest.mark.platform
def test_product_discovery_page_verification(page, base_url):
    logger.info("Running Platform Test: Jira Product Discovery page verification")
    discovery = ProductDiscoveryPage(page, base_url)
    discovery.navigate()
    
    URLValidator.assert_url_contains(page, "product-discovery")
    
    body_text = discovery.get_body_text().lower()
    logger.info("Verifying Product Discovery page body contains relevant keywords")
    assert "jira" in body_text
    assert "discovery" in body_text or "prioritization" in body_text or "roadmap" in body_text
