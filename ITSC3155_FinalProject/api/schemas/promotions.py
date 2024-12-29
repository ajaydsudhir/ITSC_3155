from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class PromotionBase(BaseModel):
    promotion_code: str
    discount: float
    expiration: datetime

class PromotionCreate(PromotionBase):
    pass

class PromotionUpdate(BaseModel):
    id: int
    promotion_code: str
    discount:float = 0.0
    expiration: datetime

class Promotion(PromotionBase):
    id: int

    class ConfigDict:
        from_attributes = True