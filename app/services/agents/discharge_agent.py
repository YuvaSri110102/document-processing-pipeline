import json
import re
from app.config import client, MODEL_NAME
from app.schemas.extraction import DischargeSchema

def discharge_agent_node(state):
    classification = state.classification
    pages = state.pages

    discharge_pages = classification.get("discharge_summary", [])

    if not discharge_pages:
        state.discharge_data = {}
        return state

    combined_text = ""
    for page_num in discharge_pages:
        combined_text += f"\nPAGE {page_num}:\n{pages[page_num][:2000]}\n"

    prompt = f"""
You are a discharge summary extraction agent.

Extract the following fields:
- diagnosis
- admission_date
- discharge_date
- physician_name

Return ONLY valid JSON. No markdown. No explanation.

Document:
{combined_text}
"""

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    raw_text = response.text.strip()

    print("\n--- RAW DISCHARGE AGENT OUTPUT ---\n")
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
        validated = DischargeSchema(**extracted_data)
        return {"discharge_data": validated.dict()}
    except Exception as e:
        print("Discharge validation failed:", e)
        return {"discharge_data": extracted_data}
    