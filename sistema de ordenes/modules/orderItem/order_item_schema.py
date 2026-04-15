from sqlmodel import SQLModel, Field
from typing import Optional
from modules.product.product_schema import ProductRead
#----------------------------------------------------------
class OrderItemCreate(SQLModel):
    product_id: int
    quantity: int = Field(gt=0)
#----------------------------------------------------------
class OrderItemRead(SQLModel):
    id: int
    order_id: int
    product_id: int
    quantity: int
    unit_price: float

    product: Optional[ProductRead] = None