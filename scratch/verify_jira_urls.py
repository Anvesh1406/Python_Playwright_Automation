from playwright.sync_api import sync_playwright

urls = [
    "https://www.atlassian.com/software/jira",
    "https://www.atlassian.com/software/jira/product-discovery",
    "https://www.atlassian.com/software/jira/service-management",
    "https://www.atlassian.com/software/jira/align",
    "https://www.atlassian.com/software/confluence",
    "https://www.atlassian.com/software/trello",
    "https://www.atlassian.com/software/bitbucket",
    "https://www.atlassian.com/software/jira/templates",
    "https://www.atlassian.com/software/jira/pricing",
    "https://www.atlassian.com/enterprise/contact"
]

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True) # headlless is fine for Atlassian
    page = browser.new_page()
    
    for url in urls:
        print(f"Checking URL: {url}")
        try:
            res = page.goto(url)
            status = res.status if res else "No response"
            title = page.title()
            print(f"  Status: {status}, Title: '{title}'")
        except Exception as e:
            print(f"  Failed with error: {e}")
            
    browser.close()
