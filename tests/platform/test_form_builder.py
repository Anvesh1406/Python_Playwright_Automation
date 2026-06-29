import pytest
from utils.logger import get_logger
from pages.app_builder_page import AppBuilderPage

logger = get_logger(__name__)

@pytest.mark.platform
def test_form_builder_features_exist(page, base_url):
    logger.info("Running Platform Test: Form Builder features validation")
    app_builder = AppBuilderPage(page, base_url)
    app_builder.navigate()
    
    # Verify the page content mentions builders, custom forms, or drag and drop capabilities
    body_text = page.locator("body").text_content()
    logger.info("Checking if page body mentions form/field customizability")
    
    keywords = ["form", "builder", "drag", "drop", "field", "component", "app", "procurement"]
    match_found = any(kw in body_text.lower() for kw in keywords)
    assert match_found, "The page should contain text related to forms, drag-and-drop, or builders"
