class MenuLocators:
    # Header Navigation
    LOGO = "img[alt*='Atlassian'], a[href*='atlassian.com'] img, img[alt*='Jira']"
    NAV_MENU = "nav, header"
    
    # Navigation Links
    NAV_SOLUTIONS = "button:has-text('Solutions'), a:has-text('Solutions')"
    NAV_PLATFORM = "button:has-text('Products'), a:has-text('Products')"
    NAV_PRICING = "a[href*='/software/jira/pricing']"
    NAV_TEMPLATES = "a[href*='/software/jira/templates']"
    NAV_CONTACT_US = "a[href*='/contact']"
    NAV_GUIDES = "a[href*='/guides']"
    
    # Atlassian Products Sub Menu Links
    SUB_PRODUCT_DISCOVERY = "a[href='/software/jira/product-discovery']"
    SUB_SERVICE_MANAGEMENT = "a[href='/software/jira/service-management']"
    SUB_ALIGN = "a[href='/software/jira/align']"
    SUB_CONFLUENCE = "a[href='/software/confluence']"
    SUB_TRELLO = "a[href='/software/trello']"
    SUB_BITBUCKET = "a[href='/software/bitbucket']"
    
    # Footer Section
    FOOTER_CONTAINER = "footer"
    FOOTER_PRIVACY = "a[href*='/privacy-policy']"
    FOOTER_TERMS = "a[href*='/customer-agreement']"
    FOOTER_COPYRIGHT = "footer, [class*='copyright'], div:has-text('©')"
