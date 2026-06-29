from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto("https://ient.io")
    page.wait_for_load_state("load")
    
    selectors = [
        "a[href='https://ient.io/']",
        ".elementskit-navbar-nav a:has-text('Platform')",
        ".elementskit-navbar-nav a:has-text('Customer Stories')",
        ".elementskit-navbar-nav a:has-text('Blogs')",
        ".elementskit-navbar-nav a:has-text('Contact Us')",
        "li.menu-item-has-children > a:has-text('Solutions')",
    ]
    
    for sel in selectors:
        loc = page.locator(sel)
        print(f"Selector: '{sel}' -> matches {loc.count()} elements.")
        for i in range(loc.count()):
            el = loc.nth(i)
            print(f"  - Element {i}: visible={el.is_visible()}, href={el.get_attribute('href')}")
            
    browser.close()
