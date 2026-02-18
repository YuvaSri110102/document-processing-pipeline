import json
from app.config import client, MODEL_NAME
import re 

DOCUMENT_TYPES = [
    "claim_forms",
    "cheque_or_bank_details",
    "identity_document",
    "itemized_bill",
    "discharge_summary",
    "prescription",
    "investigation_report",
    "cash_receipt",
    "other"
]

def segregator_node(state):
    pages = state.pages
    prompt = f"""
        You are a medical claims document classifier.

        Classify each page into one of:
        {DOCUMENT_TYPES}

        Return STRICT JSON:
        {{
        "identity_document": [page_numbers],
        "discharge_summary": [page_numbers],
        "itemized_bill": [page_numbers],
        ...
        }}

        Pages:
        """
    for page_num, text in pages.items():
        prompt += f"\nPAGE {page_num}:\n{text[:2000]}\n"

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )
    raw_text = response.text.strip()
    print("\n--- RAW GEMINI OUTPUT ---\n")
    print(raw_text)
    try:
        raw_text = re.sub(r"```json", "", raw_text)
        raw_text = re.sub(r"```", "", raw_text)
        raw_text = raw_text.strip()
        classification = json.loads(raw_text)
    except Exception as e:
        print(f"Error parsing JSON: {e}")
        classification = {}

    return {"classification": classification}
