from .base import Base
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from typing import Optional
from pydantic import BaseModel
from datetime import datetime
from sqlalchemy.orm import relationship, Mapped, mapped_column
from .users import UserRead
from .categories import CategoryRead

class Expense(Base):
    __tablename__ = 'expenses'
    __table_args__ = {'schema': 'farm'}

    id:Mapped[int] = mapped_column(primary_key=True, index=True)
    amount = Column(Float, index=True)
    description = Column(String, index=True)
    category_id = Column(Integer,ForeignKey("farm.categories.id"), index=True)
    user_id = Column(Integer, ForeignKey('farm.users.id'))
    created_at = Column(DateTime, index=True, nullable=False, default=datetime.now())

    #many to one -> users
    user:Mapped["User"] = relationship("User", back_populates="expenses")

    #many to one
    category:Mapped["Category"] = relationship("Category",back_populates="expenses")


class ExpenseCreate(BaseModel):
    amount: Optional[float] = None
    description: Optional[str] = None
    category_name: Optional[str] = None
    category_type: Optional[str] = None


class ExpenseRead(BaseModel):
    id:int
    amount: float
    description: str
    category_id: int
    created_at: datetime
    user: UserRead
    category: CategoryRead

    