from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto("https://www.atlassian.com/enterprise/contact")
    page.wait_for_load_state("networkidle")
    
    # Let's find the submit button. We can find button with text "Submit" or "Send"
    # Let's list all buttons
    buttons = page.locator("button")
    print(f"Total buttons found: {buttons.count()}")
    submit_btn = None
    for i in range(buttons.count()):
        btn = buttons.nth(i)
        txt = btn.inner_text().strip()
        print(f"  Button {i}: text='{txt}', type='{btn.get_attribute('type')}'")
        if "submit" in (btn.get_attribute("type") or "").lower() or "submit" in txt.lower() or "send" in txt.lower():
            submit_btn = btn
            
    if submit_btn:
        print(f"Clicking submit button: '{submit_btn.inner_text().strip()}'")
        submit_btn.click()
        page.wait_for_timeout(2000)
        
        # Let's look for elements containing validation errors
        # In Atlassian design system, errors are often in elements with id containing 'error' or class containing 'error'
        # or inside divs with role='alert'
        errors = page.locator("[id$='-error'], .error, [role='alert'], div:has-text('required'), div:has-text('Required')")
        print(f"\nErrors found: {errors.count()}")
        for i in range(errors.count()):
            err = errors.nth(i)
            if err.is_visible():
                print(f"  Error {i}: id='{err.get_attribute('id')}', tag={err.evaluate('el => el.tagName')}, text='{err.inner_text().strip()}'")
                
    browser.close()
