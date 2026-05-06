import re

def clean_text(text):
    # 1. lowercase
    text = text.lower()

    # 2. remove special characters
    text = re.sub(r'[^a-zA-Z0-9\s]', ' ', text)

    # 3. remove extra spaces
    text = re.sub(r'\s+', ' ', text).strip()

    return text