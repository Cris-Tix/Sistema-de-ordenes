from sqlmodel import SQLModel
from datetime import datetime
from modules.orderItem.order_item_schema import OrderItemCreate, OrderItemRead
#----------------------------------------------------------

class OrderCreate(SQLModel):
    user_email:str
    items: list[OrderItemCreate] = []
#----------------------------------------------------------
class OrderRead(SQLModel):
    id: int
    user_email : str
    total_amount: float
    created_at: datetime

    items: list[OrderItemRead] = []