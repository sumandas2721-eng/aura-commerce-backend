from sqlalchemy import Column, Integer, Float, String
from db import Base

class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    total = Column(Float)
    status = Column(String)
