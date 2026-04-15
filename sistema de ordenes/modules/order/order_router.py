from fastapi import APIRouter, Depends, HTTPException, Query
from modules.order.order_schema import OrderCreate, OrderRead
from core.database import get_session
from sqlmodel import Session
from .order_service import create_order_db, list_order, get_order_by_id

#----------------------------------------------------------
order_router = APIRouter(prefix="/order", tags=["Orders"])
#----------------------------------------------------------
#Crear orden
@order_router.post("/", response_model=OrderRead)
def create(order: OrderCreate,
           session: Session = Depends(get_session)):
    try:
        return create_order_db(session, order)
    except ValueError as e:
        raise HTTPException(status_code=404,
                            detail=str(e))
#----------------------------------------------------------
#Get orden por id
@order_router.get("/{order_id}", response_model=OrderRead)
def get_by_id(order_id: int,
              session: Session = Depends(get_session)):
    try:
        return get_order_by_id(session, order_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
#----------------------------------------------------------
#Get lista de ordenes
@order_router.get("/", response_model=list[OrderRead])
def gel_all(session: Session = Depends(get_session),
            offset: int = 0,
            limit: int = Query(
                default=10,
                le=100
            )):
    return list_order(session, offset, limit)
