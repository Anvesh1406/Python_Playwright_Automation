from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, channel="chrome")
    page = browser.new_page()
    page.goto("https://www.coupa.com/contact-us")
    page.wait_for_load_state("load")
    
    # Click submit
    btn = page.locator("button[type='submit']").first
    btn.click()
    page.wait_for_timeout(2000)
    
    errors = page.locator(".mktoError")
    print(f"Found {errors.count()} .mktoError elements:")
    for i in range(errors.count()):
        err = errors.nth(i)
        print(f"\nError {i} HTML:")
        print(err.evaluate("el => el.outerHTML"))
        
    browser.close()
