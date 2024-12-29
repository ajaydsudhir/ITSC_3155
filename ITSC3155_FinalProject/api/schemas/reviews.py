from pydantic import BaseModel
from datetime import datetime

class ReviewBase(BaseModel):
    #review_id: int
    order_id: int
    customer_name: str
    rating: int
    comment: str
    #created_at: datetime

class ReviewCreate(ReviewBase):
    pass


class ReviewUpdate(BaseModel):
    rating: int | None = None
    comment: str | None = None


class Review(ReviewBase):
    id: int
    #created_at: datetime

    class ConfigDict:
        from_attributes = True