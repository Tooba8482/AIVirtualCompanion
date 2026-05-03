import re

def anonymize_text(prompt: str) -> str:

    # mask Emails using given regex
    prompt = re.sub(r'\b[\w\.-]+@[\w\.-]+\.\w+\b', '[EMAIL]', prompt)

    # mask phone numbers using given regex
    prompt = re.sub(r'\b\d{10,13}\b', '[PHONE]', prompt)

    # ID-like patterns (e.g. CNIC)
    prompt = re.sub(r'\b\d{5}-\d{7}-\d\b', '[ID]', prompt)

   
    # (upgrade to spaCy / transformers NER in future versions)
    return prompt