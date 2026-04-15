# nlp/extractor.py
# Extracts date and medical flag from the request description

import re
from datetime import datetime


def extract_details(text):
    # list of words that indicate a medical reason
    medical_words = ["medical", "hospital", "doctor", "emergency", "sick"]

    # check if any medical word is in the description
    medical_flag = any(word in text.lower() for word in medical_words)

    # look for a date in YYYY-MM-DD format
    match = re.search(r"\d{4}-\d{2}-\d{2}", text)
    request_date = None

    if match:
        request_date = datetime.strptime(match.group(), "%Y-%m-%d").date()

    return {
        "medical_flag": medical_flag,
        "request_date": request_date
    }
