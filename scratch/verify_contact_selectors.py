from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto("https://www.atlassian.com/enterprise/contact")
    page.wait_for_load_state("load")
    
    # Click Submit
    page.locator("button:has-text('Submit')").first.click()
    page.wait_for_timeout(2000)
    
    fields = ["firstName", "lastName", "email", "company", "title"]
    for field in fields:
        sel = f"[id^='{field}-'][id$='-error']"
        loc = page.locator(sel)
        print(f"Selector '{sel}': matches {loc.count()} elements.")
        if loc.count() > 0:
            print(f"  Text: '{loc.first.inner_text().strip()}'")
            
    browser.close()
