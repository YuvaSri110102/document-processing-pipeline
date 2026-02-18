from pydantic import BaseModel
from typing import List, Optional

class IdentitySchema(BaseModel):
    patient_name: str
    date_of_birth: str
    id_number: str
    policy_number: Optional[str] = None

class DischargeSchema(BaseModel):
    diagnosis: str
    admission_date: str
    discharge_date: str
    physician_name: str

class LineItem(BaseModel):
    description: str
    quantity: float
    rate: float
    amount: float

class BillSchema(BaseModel):
    line_items: List[LineItem]
    subtotal: float
    tax: float
    total_amount: float
    insurance_payment: Optional[float] = None
    patient_responsibility: Optional[float] = None

class ItemizedSchema(BaseModel):
    bills: List[BillSchema]
