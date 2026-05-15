from .base import Base
from sqlalchemy import Column, ForeignKey, Integer, String, Float, DateTime
from datetime import datetime
from typing import Optional
from sqlalchemy.orm import relationship, Mapped
from .orders_product import Order_Product
from pydantic import BaseModel

class Product(Base):
    __tablename__ = 'products'
    __table_args__ = {'schema': 'farm'}

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    quantity = Column(Integer, index=True)
    price = Column(Float)
    category_id = Column(Integer, ForeignKey('farm.categories.id'), index=True)
    unit = Column(String)
    created_at = Column(DateTime, default=datetime.now())

    #many to one -> categories
    categories:Mapped["Category"] = relationship("Category", back_populates="products")

    #many to many -> products
    orders = relationship(
        "Order",
        secondary=Order_Product,
        back_populates="products"
    )



class ProductCreate(BaseModel):
    id: Optional[int] = None
    name: Optional[str] = None
    quantity: Optional[int] = None
    price: Optional[float] = None
    category: Optional[str] = None
    unit: Optional[str] = None
