from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, channel="chrome")
    page = browser.new_page()
    
    print("=== Navigating to Atlassian Enterprise Contact Page ===")
    page.goto("https://www.atlassian.com/enterprise/contact")
    page.wait_for_load_state("load")
    
    print(f"Contact Page Title: '{page.title()}'")
    
    # Let's find forms and fields
    forms = page.locator("form")
    print(f"Forms found: {forms.count()}")
    for i in range(forms.count()):
        form = forms.nth(i)
        print(f"  Form {i}: id='{form.get_attribute('id')}', class='{form.get_attribute('class')}'")
        
    # Let's check what input fields are visible
    inputs = page.locator("form input, form select, form textarea, form button")
    print(f"Form control elements found: {inputs.count()}")
    for i in range(inputs.count()):
        inp = inputs.nth(i)
        if inp.is_visible():
            print(f"  Control: tag={inp.evaluate('el => el.tagName')}, type={inp.get_attribute('type')}, name={inp.get_attribute('name')}, id={inp.get_attribute('id')}, placeholder={inp.get_attribute('placeholder')}")
            
    # Let's click the first submit button to trigger errors
    btn = page.locator("button[type='submit'], input[type='submit'], button:has-text('Submit'), button:has-text('Send')").first
    if btn.count() > 0 and btn.is_visible():
        print("Clicking submit button...")
        btn.click()
        page.wait_for_timeout(2000)
        
        # Look for validation errors
        errors = page.locator(".error, .invalid, .errorMessage, [aria-invalid='true']")
        print(f"Validation error elements found: {errors.count()}")
        for i in range(errors.count()):
            err = errors.nth(i)
            if err.is_visible():
                print(f"  Error {i}: tag={err.evaluate('el => el.tagName')}, text='{err.inner_text().strip()}'")
                
    browser.close()
