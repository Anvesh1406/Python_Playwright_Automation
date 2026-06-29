from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto("https://ient.io")
    page.wait_for_load_state("load")
    
    # Grab all elements matching h1, h2, h3, h4, h5, h6
    elements = page.locator("h1, h2, h3, h4, h5, h6")
    count = elements.count()
    print(f"Found {count} headings on the home page:")
    for i in range(count):
        el = elements.nth(i)
        is_visible = el.is_visible()
        tag = el.evaluate("el => el.tagName")
        text = el.inner_text().strip()
        if is_visible and text:
            print(f"  - Tag={tag}, Text='{text[:100]}...'")
            
    browser.close()
