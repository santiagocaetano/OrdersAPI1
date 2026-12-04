from fastapi import APIRouter, Depends, HTTPException
from models import Order, db
from sqlalchemy.orm import sessionmaker
from dependencies import get_session
from schemas import OrderSchema


orders_router = APIRouter(prefix="/orders", tags=["orders"])




@orders_router.get("/")
async def index():
    return {"message": "orders router begins here"}


@orders_router.post("/register_order")
async def register_order(o: OrderSchema, session = Depends(get_session)):
    new_order = Order(o.user_id)
    session.add(new_order)
    session.commit()
    return {"message": "Order created with success"}, 200