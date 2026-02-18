from typing import Dict, List, Any
from pydantic import BaseModel

class GraphState(BaseModel):
    claim_id: str
    pages: Dict[int, str]
    classification: Dict[str, List[int]] = {}
    identity_data: Dict[str, Any] = {}
    discharge_data: Dict[str, Any] = {}
    itemized_data: Dict[str, Any] = {}
    final_output: Dict[str, Any] = {}
