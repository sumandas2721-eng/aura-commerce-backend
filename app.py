from fastapi import FastAPI
from db import engine, Base

# models import (tables create করার জন্য)
from models.user import User
from models.product import Product
from models.order import Order
from models.review import Review

# routers import
from routers import auth, products, cart, orders, reviews, recommend

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Aura Commerce Backend")

# Register routers
app.include_router(auth.router, prefix="/api/auth", tags=["Auth"])
app.include_router(products.router, prefix="/api/products", tags=["Products"])
app.include_router(cart.router, prefix="/api/cart", tags=["Cart"])
app.include_router(orders.router, prefix="/api/orders", tags=["Orders"])
app.include_router(reviews.router, prefix="/api/reviews", tags=["Reviews"])
app.include_router(recommend.router, prefix="/api/recommend", tags=["Recommend"])

@app.get("/")
def root():
    return {"message": "Aura Commerce backend is running"}
