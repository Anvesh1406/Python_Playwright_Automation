class HomeLocators:
    HERO_HEADING = "h1 >> visible=true"  # First visible h1 element on the page
    HERO_SUBHEADING = "h2"
    BOOK_A_DEMO_BUTTON = "role=button[name='Book a Demo'i]"
    CONTACT_US_BUTTON = "role=button[name='Contact Us'i]"
    
    # Homepage feature blocks
    PLATFORM_CARD = "div.elementor-element:has-text('Platform')"
    SOLUTIONS_CARD = "div.elementor-element:has-text('Solutions')"
    INTEGRATIONS_SECTION = "h2:has-text('Integrations')"
