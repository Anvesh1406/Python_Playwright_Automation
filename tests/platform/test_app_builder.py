import pytest
from pages.app_builder_page import AppBuilderPage
from utils.logger import get_logger
from utils.url_validator import URLValidator

logger = get_logger(__name__)

@pytest.mark.platform
def test_app_builder_page_verification(page, base_url):
    logger.info("Running Platform Test: App Builder page verification")
    app_builder = AppBuilderPage(page, base_url)
    app_builder.navigate()
    
    URLValidator.assert_url_contains(page, "app-builder")
    
    body_text = app_builder.get_body_text().lower()
    logger.info("Verifying App Builder page body contains relevant keywords")
    assert "platform" in body_text or "builder" in body_text or "app" in body_text or "code" in body_text
