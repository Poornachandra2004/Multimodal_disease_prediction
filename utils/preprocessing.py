import re

def clean_clinical_text(text):
    text = re.sub(r'\W+', ' ', text)
    text = text.lower().strip()
    return text