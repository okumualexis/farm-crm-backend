from .base import Base
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from datetime import datetime
from typing import Optional
from sqlalchemy.orm import Mapped, relationship
from .orders_product import Order_Product
from pydantic import BaseModel
from models.users import User

class Order(Base):
    __tablename__ = 'orders'
    __table_args__ = {'schema': 'farm'}

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    phone_number = Column(String, index=True)
    customer = Column(String, index=True)
    quantity = Column(Float)
    unit_price = Column(Float)
    user_id = Column(Integer, ForeignKey('farm.users.id'), index=True)
    created_at = Column(DateTime, default=datetime.now())

    #many to one -> users
    users:Mapped["User"] = relationship("User", back_populates="orders")

    #many to many -> products
    products = relationship(
        "Product",
        secondary=Order_Product,
        back_populates="orders"
    )

class SaleRead(BaseModel):
    id:int
    name:str
    quantity:float
    unit_price:float
    customer:str
    phone_number:str
    created_at:datetime
    user:str

class CreateSale(BaseModel):
    name:Optional[str] = None
    quantity:Optional[float] = None
    unit_price:Optional[float] = None
    customer:Optional[str] = None
    phone_number:Optional[str] = None


