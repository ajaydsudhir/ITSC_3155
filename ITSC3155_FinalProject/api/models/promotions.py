from sqlalchemy import Column, Integer, String, DATETIME, DECIMAL, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from ..dependencies.database import Base

class Promotions(Base):
    __tablename__ = 'promotions'

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    promotion_code = Column(String(25), unique=True, nullable=False, index=True)
    discount = Column(DECIMAL, nullable=False)
    expiration = Column(DATETIME, nullable=False, server_default=str(datetime.now()))
