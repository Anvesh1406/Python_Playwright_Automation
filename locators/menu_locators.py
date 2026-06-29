class MenuLocators:
    # Header Navigation
    LOGO = "a[href='https://ient.io/']"
    NAV_MENU = ".elementskit-navbar-nav"
    
    # Navigation Links (Top level)
    NAV_SOLUTIONS = "li.menu-item-has-children > a:has-text('Solutions')"
    NAV_PLATFORM = ".elementskit-navbar-nav a:has-text('Platform')"
    NAV_PRICING = "a[href='https://ient.io/pricing/'], a:has-text('Pricing')"
    NAV_CUSTOMER_STORIES = ".elementskit-navbar-nav a:has-text('Customer Stories')"
    NAV_BLOGS = ".elementskit-navbar-nav a:has-text('Blogs')"
    NAV_CONTACT_US = ".elementskit-navbar-nav a:has-text('Contact Us')"
    
    # Solutions Dropdown items
    SUB_VENDOR_PORTAL = "a[href='https://ient.io/solutions/vendor-portal/']"
    SUB_RFQ = "a[href='https://ient.io/solutions/vendor-portal/request-for-quotation/']"
    SUB_PO = "a[href='https://ient.io/solutions/vendor-portal/purchase-order-to-invoice/']"
    SUB_GRN = "a[href='https://ient.io/solutions/goods-receipt-note/']"
    SUB_INVOICE = "a[href='https://ient.io/solutions/vendor-portal/invoice/']"
    SUB_SUPPLY_CHAIN = "a[href='https://ient.io/solutions/supply-chain-procurement/']"
    SUB_WORKFLOW = "a[href='https://ient.io/solutions/work-flow-management/']"
    
    # Footer Section
    FOOTER_CONTAINER = "footer"
    FOOTER_PRIVACY = "a[href='https://ient.io/privacy-policy/']"
    FOOTER_TERMS = "a[href='https://ient.io/terms-of-use/']"
    FOOTER_COPYRIGHT = ".hfe-single-menu-layout, .elementor-widget-text-editor:has-text('©')"
