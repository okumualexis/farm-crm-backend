from datetime import datetime
from sqlalchemy import Column, Integer, String, text, DateTime
from pydantic import BaseModel
from typing import Optional, List
from .base import Base
from sqlalchemy.orm import relationship, Mapped
from .base import Base

class Category(Base):
    __tablename__ = 'categories'
    __table_args__ = {'schema': 'farm'}

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    type = Column(String)
    created_at = Column(DateTime, default=datetime.now())
    
    #one to many -> products
    products:Mapped[List["Product"]] = relationship("Product", back_populates="categories")

    #one to many
    expenses:Mapped[List["Expense"]] = relationship("Expense",back_populates="category")


class CategoryRead(BaseModel):
    id: int
    name: str
    type: str
    created_at: datetime


class CategoryCreate(BaseModel):
    name: str
    type: str

class CategoryUpdate(BaseModel):
    name: Optional[str] = None
    type: Optional[str] = None