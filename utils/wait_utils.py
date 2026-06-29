from utils.logger import get_logger

logger = get_logger(__name__)

def wait_for_element_visible(page, selector, timeout=10000):
    try:
        logger.info(f"Waiting for element: {selector} to be visible")
        element = page.locator(selector)
        element.wait_for(state="visible", timeout=timeout)
        return element
    except Exception as e:
        logger.error(f"Element {selector} did not become visible within {timeout}ms: {str(e)}")
        raise e

def wait_for_element_clickable(page, selector, timeout=10000):
    try:
        logger.info(f"Waiting for element: {selector} to be clickable")
        element = page.locator(selector)
        # Playwright auto-waits for clickability during click(), but we can check attached/visible state
        element.wait_for(state="visible", timeout=timeout)
        return element
    except Exception as e:
        logger.error(f"Element {selector} is not ready/clickable within {timeout}ms: {str(e)}")
        raise e

def wait_for_url(page, url_pattern, timeout=10000):
    try:
        logger.info(f"Waiting for URL to match: {url_pattern}")
        page.wait_for_url(url_pattern, timeout=timeout)
    except Exception as e:
        logger.error(f"URL did not match {url_pattern} within {timeout}ms. Current URL: {page.url}")
        raise e
