class ContactLocators:
    # Contact Form for Atlassian Enterprise Sales page
    FORM_CONTAINER = "form:has(input[name='email'])"
    FIRST_NAME_INPUT = "input[name='firstName']"
    LAST_NAME_INPUT = "input[name='lastName']"
    EMAIL_INPUT = "input[name='email']"
    COMPANY_INPUT = "input[name='company']"
    TITLE_INPUT = "input[name='title']"
    MESSAGE_INPUT = "textarea[name='opportunity_Description__c']"
    SUBMIT_BUTTON = "button:has-text('Submit')"
    
    # Success/Error Messages
    SUCCESS_CONFIRMATION = "h1:has-text('Thank you'), h2:has-text('Thank you'), div:has-text('Thank you')"
    FIELD_ERROR = "div.errorMessage"
    REQUIRED_FIRST_NAME_ERROR = "[id^='firstName-'][id$='-error']"
    REQUIRED_LAST_NAME_ERROR = "[id^='lastName-'][id$='-error']"
    REQUIRED_EMAIL_ERROR = "[id^='email-'][id$='-error']"
    REQUIRED_COMPANY_ERROR = "[id^='company-'][id$='-error']"
    REQUIRED_TITLE_ERROR = "[id^='title-'][id$='-error']"
