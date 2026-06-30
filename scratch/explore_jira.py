from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, channel="chrome")
    page = browser.new_page()
    
    print("=== Navigating to Atlassian Jira Homepage ===")
    page.goto("https://www.atlassian.com/software/jira")
    page.wait_for_load_state("load")
    
    print(f"Jira Homepage Title: '{page.title()}'")
    
    # 1. Look for logo
    print("\n--- Looking for Logo ---")
    logo_selectors = [
        "a[href='/'] img",
        "a[href*='atlassian.com'] img",
        "header img",
        "img[alt*='Atlassian']",
        "img[alt*='Jira']"
    ]
    for sel in logo_selectors:
        loc = page.locator(sel)
        if loc.count() > 0:
            print(f"Selector '{sel}' matches {loc.count()} elements. First visible: {loc.first.is_visible()}")
            
    # 2. Look for navigation links in header
    print("\n--- Looking for Nav Links ---")
    nav_links = page.locator("header a, nav a")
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
                
    # 3. Find Contact Us page link
    print("\n--- Looking for Contact Us or Support link ---")
    contact_link = page.locator("a:has-text('Contact'), a:has-text('Support'), a[href*='contact']").first
    if contact_link.count() > 0:
        print(f"Contact link text: '{contact_link.inner_text()}', href: '{contact_link.get_attribute('href')}'")
        
    browser.close()
