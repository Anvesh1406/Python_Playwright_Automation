import os
from datetime import datetime
from utils.logger import get_logger

logger = get_logger(__name__)

def take_screenshot(page, name="screenshot"):
    try:
        # Resolve target path relative to workspace root ient-website-automation/
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        screenshots_dir = os.path.join(base_dir, "screenshots")
        os.makedirs(screenshots_dir, exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{name}_{timestamp}.png"
        filepath = os.path.join(screenshots_dir, filename)
        
        page.screenshot(path=filepath, full_page=True)
        logger.info(f"Screenshot taken: {filepath}")
        return filepath
    except Exception as e:
        logger.error(f"Failed to capture screenshot: {str(e)}")
        return None
