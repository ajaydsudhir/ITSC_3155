from sqlalchemy import Column, Integer, String, Text, ForeignKey
from ..dependencies.database import Base

class Review(Base):
    __tablename__ = 'reviews'

    id = Column(Integer, primary_key=True, autoincrement=True)
    customer_name = Column(String(255), nullable=False)
    order_id = Column(Integer, ForeignKey('orders.id'), nullable=False)
    rating = Column(Integer, nullable=False)  # Assuming a rating from 1 to 5
    comment = Column(Text, nullable=True)
