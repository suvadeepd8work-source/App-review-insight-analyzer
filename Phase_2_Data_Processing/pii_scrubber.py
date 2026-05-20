import re

def scrub_pii(text: str) -> str:
    """
    Removes email addresses, phone numbers, and potential account IDs using regex.
    """
    if not text:
        return text

    # Redact Emails
    email_pattern = r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+'
    text = re.sub(email_pattern, '[REDACTED_EMAIL]', text)

    # Redact Phone Numbers (10-13 digits)
    phone_pattern = r'\b(?:\+?91[\-\s]?)?[6789]\d{9}\b|\b\d{10,13}\b'
    text = re.sub(phone_pattern, '[REDACTED_PHONE]', text)

    # Redact potential UPI IDs
    upi_pattern = r'\b[a-zA-Z0-9.\-_]+@[a-zA-Z]+\b'
    text = re.sub(upi_pattern, '[REDACTED_ACCOUNT_ID]', text)

    return text
