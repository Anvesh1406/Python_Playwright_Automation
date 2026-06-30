from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(
        headless=False,
        channel="chrome"
    )
    page = browser.new_page()
    
    print("=== Navigating to Coupa Homepage ===")
    page.goto("https://www.coupa.com")
    page.wait_for_load_state("load")
    
    print(f"Homepage Title: '{page.title()}'")
    
    # 1. Look for logo
    print("\n--- Looking for Logo ---")
    logo_selectors = [
        "a[href='/'] img",
        "a[href='https://www.coupa.com/'] img",
        "header img",
        "img[alt*='Coupa']",
        "img[src*='logo']"
    ]
    for sel in logo_selectors:
        loc = page.locator(sel)
        if loc.count() > 0:
            print(f"Selector '{sel}' matches {loc.count()} elements. First visible: {loc.first.is_visible()}")
            
    # 2. Look for navigation links in header
    print("\n--- Looking for Nav Links ---")
    nav_links = page.locator("header a, nav a, ul a")
    count = nav_links.count()
    print(f"Total nav links found: {count}")
    printed = 0
    for i in range(count):
        el = nav_links.nth(i)
        text = el.inner_text().strip()
        href = el.get_attribute("href")
        if text and href and el.is_visible():
            print(f"  Link: Text='{text}', href='{href}'")
            printed += 1
            if printed > 30:
                break
                
    # 3. Navigate to Contact Us page
    print("\n--- Navigating to Contact Us ---")
    contact_url = "https://www.coupa.com/contact-us"
    page.goto(contact_url)
    page.wait_for_load_state("networkidle")
    print(f"Contact Us Title: '{page.title()}'")
    
    # Let's find forms and fields
    forms = page.locator("form")
    print(f"Forms found on Contact Us: {forms.count()}")
    for i in range(forms.count()):
        form = forms.nth(i)
        print(f"  Form {i}: id='{form.get_attribute('id')}', class='{form.get_attribute('class')}'")
        
    inputs = page.locator("form input, form select, form textarea, form button")
    print(f"Form control elements found: {inputs.count()}")
    for i in range(inputs.count()):
        inp = inputs.nth(i)
        if inp.is_visible():
            print(f"  Control: type={inp.get_attribute('type')}, name={inp.get_attribute('name')}, id={inp.get_attribute('id')}, placeholder={inp.get_attribute('placeholder')}")
            
    browser.close()
