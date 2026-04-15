from sqlmodel import Field, SQLModel, Relationship
from typing import Optional, TYPE_CHECKING
from datetime import datetime, timezone

if TYPE_CHECKING:
    from modules.orderItem.order_item_model import OrderItem


class Order(SQLModel, table = True):
    id: Optional[int] = Field(
        default=None,
        primary_key= True  
    )
    user_email: str
    total_amount: float
    created_at: datetime = Field(
    default_factory=lambda: datetime.now(timezone.utc)
    )

    items: list["OrderItem"] = Relationship(back_populates="order")
