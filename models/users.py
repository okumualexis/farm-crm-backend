from datetime import datetime
from sqlalchemy.orm import relationship, Mapped
from sqlalchemy import Column, DateTime, Integer, String, text
from pydantic import BaseModel
from typing import Optional, List
from .base import Base

class User(Base):
    __tablename__ = 'users'
    __table_args__ = {"schema": "farm"}

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    password = Column(String, nullable=False)
    full_name = Column(String, nullable=False)
    role = Column(String, nullable=False, default='user')
    created_at = Column(DateTime, index=True, nullable=False, default=datetime.now())

    #one to many -> expenses
    expenses:Mapped[List["Expense"]] = relationship("Expense", back_populates='user')

    #one to many -> orders
    orders:Mapped[List["Order"]] = relationship("Order", back_populates="users")

    def __repr__(self):
        return f"<User(id={self.id}, email='{self.email}', full_name='{self.full_name}', role='{self.role}')>"
    

class UserCreate(BaseModel):
    email: str
    password: str
    full_name: str
    role: str = 'user'

class UserRead(BaseModel):
    id: int
    email: str
    full_name: str
    role: str


class UserUpdate(BaseModel):
    email: Optional[str] = None
    password: Optional[str] = None
    full_name: Optional[str] = None
    role: Optional[str] = None

class UserLogin(BaseModel):
    email: str
    password: str
