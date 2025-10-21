import random

def predict_fraud(extracted_text):
    # Example: check for common fake patterns
    if "XXXX" in extracted_text or len(extracted_text) < 50:
        return random.randint(70, 95), "Fake Aadhaar suspected"
    else:
        return random.randint(0, 30), "Genuine Aadhaar"
