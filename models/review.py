from sqlalchemy import Column, Integer, String
from db import Base

class Review(Base):
    __tablename__ = "reviews"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    product_id = Column(Integer)
    rating = Column(Integer)
    comment = Column(String)
