from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database.db_connection import engine
from models.base import Base
from models.categories import Category
from models.expenses import Expense
from models.orders import Order
from models.orders_product import Order_Product
from models.products import Product
from models.users import User
from routes import (
    users,
    category,
    expense,
    product,
    sale
    )


app = FastAPI(title="James's Farm Management API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000","https://farm-crm-one.vercel.app"],          # 👈 allowed frontend URLs
    allow_credentials=True,
    allow_methods=["*"],            # GET, POST, PATCH, etc.
    allow_headers=["*"],            # allow all headers
)

Base.metadata.create_all(engine)



app.include_router(users.router)
app.include_router(category.router)
app.include_router(product.router)
app.include_router(expense.router)
app.include_router(sale.router)


