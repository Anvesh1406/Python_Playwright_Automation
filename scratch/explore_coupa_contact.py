from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(
        headless=False,
        channel="chrome"
    )
    page = browser.new_page()
    
    print("=== Navigating to Contact Us ===")
    page.goto("https://www.coupa.com/contact-us")
    page.wait_for_load_state("networkidle")
    
    # Let's find all visible submit buttons
    buttons = page.locator("button[type='submit'], input[type='submit']")
    print(f"Total submit buttons found: {buttons.count()}")
    
    # We want to click the one that is visible
    clicked = False
    for i in range(buttons.count()):
        btn = buttons.nth(i)
        if btn.is_visible():
            print(f"Clicking submit button {i}")
            btn.click()
            clicked = True
            break
            
    if not clicked:
        # Try finding mktoButton
        btn = page.locator(".mktoButton").first
        if btn.count() > 0 and btn.is_visible():
            print("Clicking .mktoButton")
            btn.click()
            clicked = True
            
    page.wait_for_timeout(3000)  # Wait for validation errors to appear
    
    # Let's check for visible error elements
    # Marketo forms usually use .mktoErrorMsg or .mktoError
    error_elements = page.locator(".mktoErrorMsg, .mktoError, .error, .validation-error, [aria-invalid='true']")
    print(f"\nError elements found: {error_elements.count()}")
    for i in range(error_elements.count()):
        err = error_elements.nth(i)
        if err.is_visible():
            print(f"  Error {i}: class='{err.get_attribute('class')}', text='{err.inner_text().strip()}'")
            
    # Let's also print all select elements in the form
    selects = page.locator("form select")
    print(f"\nSelect elements found: {selects.count()}")
    for i in range(selects.count()):
        sel = selects.nth(i)
        print(f"  Select {i}: name='{sel.get_attribute('name')}', id='{sel.get_attribute('id')}'")
        
    browser.close()
