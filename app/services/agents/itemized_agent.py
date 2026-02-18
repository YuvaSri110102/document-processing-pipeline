import json
import re
from app.config import client, MODEL_NAME
from app.schemas.extraction import ItemizedSchema

def itemized_agent_node(state):
    classification = state.classification
    pages = state.pages

    bill_pages = classification.get("itemized_bill", [])

    if not bill_pages:
        state.itemized_data = {}
        return state

    combined_text = ""
    for page_num in bill_pages:
        combined_text += f"\nPAGE {page_num}:\n{pages[page_num][:3000]}\n"

    prompt = f"""
You are a hospital billing extraction agent.

Extract:
- line_items (array of description, quantity, rate, amount)
- subtotal
- tax
- total_amount
- insurance_payment (if available)
- patient_responsibility (if available)

Rules:
- Remove currency symbols.
- All numeric values must be numbers, not strings.
- Return ONLY valid JSON.
- Do NOT return markdown.
- Do NOT repeat output.

Document:
{combined_text}
"""

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    raw_text = response.text.strip()

    print("\n--- RAW ITEMIZED AGENT OUTPUT ---\n")
    print(raw_text)

    raw_text = re.sub(r"```json", "", raw_text)
    raw_text = re.sub(r"```", "", raw_text)
    raw_text = raw_text.strip()

    extracted_data = {}

    try:
        parsed = json.loads(raw_text)
        if isinstance(parsed, dict):
            extracted_data = parsed
        else:
            extracted_data = {"bills": parsed}
    except:
        json_candidates = re.findall(r"\{.*?\}", raw_text, re.DOTALL)

        for candidate in reversed(json_candidates):
            try:
                parsed = json.loads(candidate)
                if isinstance(parsed, dict):
                    extracted_data = parsed
                    break
            except:
                continue

    try:
        validated = ItemizedSchema(**extracted_data)
        return {"itemized_data": validated.dict()}
    except Exception as e:
        print("Itemized validation failed:", e)
        return {"itemized_data": extracted_data}
