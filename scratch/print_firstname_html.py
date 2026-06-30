from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto("https://www.atlassian.com/enterprise/contact")
    page.wait_for_load_state("load")
    
    # Click Submit
    page.locator("button:has-text('Submit')").first.click()
    page.wait_for_timeout(2000)
    
    # Find firstName input
    inp = page.locator("input[name='firstName']").first
    print("Input OuterHTML:")
    print(inp.evaluate("el => el.outerHTML"))
    
    print("\nParent OuterHTML:")
    print(inp.evaluate("el => el.parentElement.outerHTML"))
    
    print("\nParent's Parent OuterHTML:")
    print(inp.evaluate("el => el.parentElement.parentElement.outerHTML"))
    
    browser.close()
