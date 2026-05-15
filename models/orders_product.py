from sqlalchemy import ForeignKey, Table, Column, Integer
from .base import Base

Order_Product = Table(
    "order_product",
     Base.metadata,
     Column("id",Integer, primary_key=True, index=True),
     Column("order_id", ForeignKey('farm.orders.id')),
     Column("product_id", ForeignKey('farm.products.id')),
     Column("quantity", Integer, default=1),
     schema="farm"
)

