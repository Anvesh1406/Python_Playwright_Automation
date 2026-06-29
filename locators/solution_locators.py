class SolutionLocators:
    # Page Headers and Main Titles
    PAGE_TITLE = "h1.elementor-heading-title, h1"
    SECTION_HEADER = "h2.elementor-heading-title, h2"
    
    # Vendor Management / Portal Elements
    VENDOR_PORTAL_TITLE = "h1:has-text('Vendor Portal'), h1:has-text('Vendor Management')"
    VENDOR_ONBOARDING_SECTION = "h2:has-text('Vendor Onboarding')"
    
    # S2P Page Specific verification strings/locators
    RFQ_HEADING = "h1:has-text('Request for Quotation'), h1:has-text('RFQ')"
    PO_HEADING = "h1:has-text('Purchase Order')"
    GRN_HEADING = "h1:has-text('Goods Receipt Note'), h1:has-text('GRN')"
    INVOICE_HEADING = "h1:has-text('Invoice')"
    
    # Platform / App Builder Specific
    APP_BUILDER_TITLE = "h1:has-text('App Builder'), h1:has-text('DIY App Builder')"
    PLATFORM_HEADING = "h1:has-text('Platform')"
