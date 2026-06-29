import pytest
from utils.logger import get_logger
from utils.url_validator import URLValidator

logger = get_logger(__name__)

@pytest.mark.solutions
def test_workflow_management_elements(page, base_url):
    logger.info("Running Solutions Test: Workflow Management page verification")
    target_url = f"{base_url}/solutions/work-flow-management/"
    page.goto(target_url)
    page.wait_for_load_state("load")
    
    URLValidator.assert_url_contains(page, "work-flow-management")
    
    body_text = page.locator("body").text_content().lower()
    logger.info("Verifying Workflow Management page body contains relevant keywords")
    assert "workflow" in body_text or "flow" in body_text or "process" in body_text
