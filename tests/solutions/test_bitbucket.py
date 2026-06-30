import pytest
from pages.home_page import HomePage
from utils.logger import get_logger
from utils.url_validator import URLValidator

logger = get_logger(__name__)

@pytest.mark.solutions
def test_bitbucket_page(page, base_url):
    logger.info("Running Solutions Test: Bitbucket page verification")
    home = HomePage(page, base_url)
    home.navigate()
    
    # Direct navigation as fallback/verification
    target_url = f"{base_url}/software/bitbucket"
    page.goto(target_url)
    page.wait_for_load_state("load")
    
    URLValidator.assert_url_contains(page, "bitbucket")
    
    body_text = page.locator("body").text_content().lower()
    logger.info("Verifying Bitbucket page body contains relevant keywords")
    assert "bitbucket" in body_text
    assert "git" in body_text or "code" in body_text or "repository" in body_text
