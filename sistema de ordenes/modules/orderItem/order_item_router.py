from fastapi import Depends, APIRouter, HTTPException
from modules.orderItem.order_item_schema import OrderItemCreate, OrderItemRead
from core.database import get_session
from sqlmodel import Session
from .order_item_service import create_order_item_db, get_order_item_by_id, list_order_item

#----------------------------------------------------------
order_item_router = APIRouter(prefix="/OrderItem", tags=["Order Items"])
#----------------------------------------------------------
#Crear orden
@order_item_router.post("/", response_model=OrderItemRead)
def create(order_item: OrderItemCreate,
           session: Session = Depends(get_session)):
    return create_order_item_db(session, order_item)
#----------------------------------------------------------
#Get orden item por id
@order_item_router.get("/{order_item_id}", response_model=OrderItemRead)
def get_by_id(order_item_id: int, session: Session = Depends(get_session)):
    try:
        return get_order_item_by_id(session,order_item_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
#----------------------------------------------------------
#Get lista de ordenes
@order_item_router.get("/")
def get_all(session: Session = Depends(get_session)):
    return list_order_item(session)