import json
import re
from app.config import client, MODEL_NAME
from app.schemas.extraction import IdentitySchema

def id_agent_node(state):
    classification = state.classification
    pages = state.pages

    identity_pages = classification.get("identity_document", [])

    if not identity_pages:
        state.identity_data = {}
        return state

    combined_text = ""
    for page_num in identity_pages:
        combined_text += f"\nPAGE {page_num}:\n{pages[page_num][:2000]}\n"

    prompt = f"""
You are an identity extraction agent.

Extract the following fields from the document:
- patient_name
- date_of_birth
- id_number
- policy_number (if available)

Return ONLY valid JSON. No markdown. No explanation.

Document:
{combined_text}
"""

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    raw_text = response.text.strip()

    print("\n--- RAW ID AGENT OUTPUT ---\n")
    print(raw_text)

    raw_text = re.sub(r"```json", "", raw_text)
    raw_text = re.sub(r"```", "", raw_text)
    raw_text = raw_text.strip()
    match = re.search(r"\{.*\}", raw_text, re.DOTALL)
    if match:
        json_str = match.group(0)
        extracted_data = json.loads(json_str)
    else:
        extracted_data = {}
    try:
        validated = IdentitySchema(**extracted_data)
        return {"identity_data": validated.dict()}
    except Exception as e:
        print("ID validation failed:", e)