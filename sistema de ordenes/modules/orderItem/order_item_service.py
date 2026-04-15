from sqlmodel import Session, select
from .order_item_model import OrderItem
from .order_item_schema import OrderItemCreate, OrderItemRead

#----------------------------------------------------------
#Creacion de la orden item
def create_order_item_db(session: Session, data: OrderItemCreate) -> OrderItem:
    order_item = OrderItem.model_validate(data)

    session.add(order_item)
    session.commit()
    session.refresh(order_item)

    return order_item
#----------------------------------------------------------
#Traer orden item por ID
def get_order_item_by_id(session: Session, order_item_id: int) -> OrderItem:
    order_item = session.get(OrderItem, order_item_id)

    if not order_item:
        raise ValueError("Order Item no encontrado")
    
    return order_item
#----------------------------------------------------------
#Traer todas las listas de orden
def list_order_item(session: Session):
    statement = select(OrderItem)
    result = session.exec(statement)

    return result.all()