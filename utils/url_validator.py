import re
from utils.logger import get_logger

logger = get_logger(__name__)

class URLValidator:
    @staticmethod
    def is_valid_url(url):
        # Basic check to see if URL looks like a valid HTTP/HTTPS URL
        pattern = re.compile(
            r'^https?://'  # http:// or https://
            r'(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+[A-Z]{2,6}\.?|'  # domain...
            r'localhost|'  # localhost...
            r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})'  # ...or ip
            r'(?::\d+)?'  # optional port
            r'(?:/?|[/?]\S+)$', re.IGNORECASE)
        return bool(pattern.match(url))

    @staticmethod
    def assert_url_contains(page, expected_substring):
        current_url = page.url
        logger.info(f"Asserting page URL '{current_url}' contains substring '{expected_substring}'")
        assert expected_substring in current_url, f"Expected substring '{expected_substring}' not in current URL '{current_url}'"

    @staticmethod
    def assert_exact_url(page, expected_url):
        current_url = page.url
        logger.info(f"Asserting page URL is exactly '{expected_url}'")
        assert current_url == expected_url, f"Expected URL '{expected_url}' but got '{current_url}'"
