from fastapi import APIRouter, Depends, HTTPException, status
from database.db_connection import get_db
from sqlalchemy.orm import Session

from models.categories import Category
from utils.get_admn import admin
from models.products import Product, ProductCreate
from typing import List

router = APIRouter(
    prefix="/stocks",
    tags=["stocks"],
    dependencies=[Depends(admin)]
)

@router.get("/", response_model=List[ProductCreate])
def fetch_all_products(db: Session = Depends(get_db)):

    products = (
        db.query(Product, Category.name.label("category_name"))
        .join(Category, Product.category_id == Category.id)
        .all()
    )

    if not products:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Stock not found"
        )

    return [
        {
            **product.__dict__,
            "category": category_name
        }
        for product, category_name in products
    ]

@router.post("/")
def add_stock(new_product: ProductCreate, db: Session = Depends(get_db)):
    cat_name = db.query(Category).filter(Category.type == new_product.category).first()
    print(cat_name.type)
    if not cat_name:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Stock not found"
        )

    new_stock = Product(
        name=new_product.name,
        quantity=new_product.quantity,
        price=new_product.price,
        unit=new_product.unit,
        category_id=cat_name.id
    )

    try:
        db.add(new_stock)
        db.commit()
        db.refresh(new_stock)

        return {"message": "Stock added successfully"}

    except Exception as e:
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail=str(e))

@router.delete("/delete/{st_id}")
def delete_stock(st_id:int, db: Session = Depends(get_db)):
    if not id:
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail="Stock not found")

    db.query(Product).filter(Product.id == st_id).delete()
    db.commit()

    return {"message": "Stock deleted successfully"}
