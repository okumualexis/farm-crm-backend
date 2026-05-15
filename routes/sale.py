from fastapi import APIRouter, Depends, HTTPException, status
from database.db_connection import get_db
from sqlalchemy.orm import Session
from utils.get_admn import admin
from models.orders import Order,SaleRead,CreateSale
from typing import List
from models.users import User

router = APIRouter(
    prefix="/sales",
    tags=["sales"],
    dependencies=[Depends(admin)],
)

@router.get("/", response_model=List[SaleRead])
def read_sales(db: Session = Depends(get_db)):

    sales = (
        db.query(Order, User)
        .join(User, User.id == Order.user_id)
        .all()
    )

    return [
        {
            "id": order.id,
            "product": order.name,
            "quantity": order.quantity,
            "unit_price": order.unit_price,
            "customer": order.customer,
            "user_name": user.name,
            "phone_number": order.phone_number,
            "created_at": order.created_at,
        }
        for order, user in sales
    ]

@router.post("/")
def create_sale(sale: CreateSale, db: Session = Depends(get_db)):

    new_sale = Order(
        name=sale.name,
        quantity=sale.quantity,
        unit_price=sale.unit_price,
        customer=sale.customer,
        phone_number=sale.phone_number,
    )

    db.add(new_sale)
    db.commit()
    db.refresh(new_sale)

    return {
        "message": "Sale created successfully",
        "data": new_sale
    }

@router.delete("/{sale_id}")
def delete_sale(sale_id: int, db: Session = Depends(get_db)):

    sale = db.query(Order).filter(Order.id == sale_id).first()

    if not sale:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sale not found"
        )

    db.delete(sale)
    db.commit()

    return {
        "message": "Sale deleted successfully"
    }