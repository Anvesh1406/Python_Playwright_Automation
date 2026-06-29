from playwright.sync_api import sync_playwright

urls = [
    "https://ient.io/solutions/vendor-portal/",
    "https://ient.io/solutions/vendor-portal/request-for-quotation/",
    "https://ient.io/solutions/vendor-portal/purchase-order-to-invoice/",
    "https://ient.io/solutions/goods-receipt-note/",
    "https://ient.io/solutions/vendor-portal/invoice/",
    "https://ient.io/app-builder/"
]

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    
    for url in urls:
        print(f"\nPage: {url}")
        page.goto(url)
        page.wait_for_load_state("load")
        
        # Grab all h1 and h2 elements that are not inside header
        # In Elementor, main content is usually in .elementor or div#content or similar
        # Let's find h1 and h2 elements, filtering out any that contain 'by RRS Solutions' or are inside header
        headings = page.locator("h1, h2")
        count = headings.count()
        found_headings = 0
        for i in range(count):
            el = headings.nth(i)
            text = el.inner_text().strip()
            is_visible = el.is_visible()
            tag = el.evaluate("el => el.tagName")
            
            # Let's ignore navigation headers or logo
            if "rrs solutions" in text.lower() or "english" in text.lower() or "contact us" in text.lower():
                continue
                
            if is_visible and text:
                print(f"  - Tag={tag}, Text='{text}'")
                found_headings += 1
                if found_headings >= 5:
                    break
                    
    browser.close()
