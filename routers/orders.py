from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from db import SessionLocal
from models.order import Order

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create_order(user_id: int, total: float, db: Session = Depends(get_db)):
    order = Order(user_id=user_id, total=total, status="Placed")
    db.add(order)
    db.commit()
    return {"message": "Order created"}
