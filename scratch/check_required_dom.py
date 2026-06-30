from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto("https://www.atlassian.com/enterprise/contact")
    page.wait_for_load_state("networkidle")
    
    # Click submit
    page.locator("button:has-text('Submit')").first.click()
    page.wait_for_timeout(2000)
    
    # Find elements with text 'Required'
    required_els = page.locator("div, p, span").filter(has_text="Required")
    count = required_els.count()
    print(f"Found {count} elements with text 'Required':")
    for i in range(count):
        el = required_els.nth(i)
        if el.is_visible():
            text = el.inner_text().strip()
            # print selector relative to container
            # let's evaluate its class name and tag and parent outerHTML (truncated)
            class_name = el.get_attribute("class")
            parent_tag = el.evaluate("el => el.parentElement.tagName")
            parent_class = el.evaluate("el => el.parentElement.className")
            print(f"Element {i}: text='{text}', tag={el.evaluate('el => el.tagName')}, class='{class_name}', parent_tag='{parent_tag}', parent_class='{parent_class}'")
            
    browser.close()
