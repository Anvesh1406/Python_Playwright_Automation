class ContactLocators:
    # Contact Form 1 / 2 / 3 (WPForms with ID 933)
    FORM_CONTAINER = "form#wpforms-form-933"
    FULL_NAME_INPUT = "#wpforms-933-field_4"
    EMAIL_INPUT = "#wpforms-933-field_2"
    MOBILE_INPUT = "#wpforms-933-field_3"
    CITY_INPUT = "#wpforms-933-field_10"
    MESSAGE_INPUT = "#wpforms-933-field_18"
    SUBMIT_BUTTON = "button[type='submit'][id='wpforms-submit-933'], #wpforms-submit-933"
    
    # Success/Error Messages
    SUCCESS_CONFIRMATION = ".wpforms-confirmation-container-full"
    FIELD_ERROR = ".wpforms-error"
    REQUIRED_NAME_ERROR = "#wpforms-93453-field_4-error"
    REQUIRED_EMAIL_ERROR = "#wpforms-933-field_2-error"
    REQUIRED_MOBILE_ERROR = "#wpforms-933-field_3-error"
