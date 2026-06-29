import pytest
from utils.logger import get_logger
from pages.app_builder_page import AppBuilderPage

logger = get_logger(__name__)

@pytest.mark.platform
def test_process_builder_features_exist(page, base_url):
    logger.info("Running Platform Test: Process Builder features validation")
    app_builder = AppBuilderPage(page, base_url)
    app_builder.navigate()
    
    # Verify the page content mentions process automation, workflow, or business logic
    body_text = page.locator("body").text_content()
    logger.info("Checking if page body mentions workflow/process definition")
    
    keywords = ["process", "workflow", "logic", "flow", "automation", "builder", "business"]
    match_found = any(kw in body_text.lower() for kw in keywords)
    assert match_found, "The page should contain text related to workflow, process, or automation builders"
