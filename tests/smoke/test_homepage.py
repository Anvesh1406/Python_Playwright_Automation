import pytest
from pages.home_page import HomePage
from utils.logger import get_logger

logger = get_logger(__name__)

@pytest.mark.smoke
def test_homepage_title_and_hero(page, base_url):
    logger.info("Running Smoke Test: Homepage Title and Hero validation")
    home = HomePage(page, base_url)
    home.navigate()
    
    title = home.get_title()
    logger.info(f"Verified Homepage title is: {title}")
    assert "Home - IENT" in title or "IENT" in title
    
    hero_text = home.get_hero_heading_text()
    logger.info(f"Verified Homepage hero heading is: {hero_text}")
    assert any(kw in hero_text.lower() for kw in ["procurement", "source-to-pay", "workflow", "diy", "adapts", "platform", "rrs", "solutions", "collaboration", "analytics"])
