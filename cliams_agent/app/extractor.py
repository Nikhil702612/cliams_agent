import re
import pdfplumber




def extract_text_from_pdf(file_path: str) -> str:
    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text

def extract_fields(text: str) -> dict:
    fields = {}

    patterns = {
        "policyNumber": r"POLICY NUMBER[:\s]*([A-Z0-9\-]+)",
        "policyholderName": r"NAME OF INSURED.*?:\s*(.+)",
        "incidentDate": r"DATE OF LOSS.*?:\s*([0-9/]+)",
        "incidentLocation": r"LOCATION OF LOSS.*?:\s*(.+)",
        "estimatedDamage": r"ESTIMATE AMOUNT[:\s]*\$?([0-9,]+)",
        "claimType": r"(injury|damage|theft)",
    }

    for key, pattern in patterns.items():
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            fields[key] = match.group(1).strip()

    return fields
