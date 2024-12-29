from fastapi.openapi.models import Schema
from pydantic import BaseModel
from datetime import datetime
from typing import Optional



class PaymentBase(BaseModel):
    order_id: int
    card_info: Optional[str]
    payment_type: Optional[str]
    transaction_status: Optional[str]


class PaymentCreate(PaymentBase):
    card_info: str
    payment_type: str
    transaction_status: str

class PaymentUpdate(PaymentBase):
    pass

class PaymentSchema(PaymentBase):
    id: int

    class Config:
        from_attributes = True



