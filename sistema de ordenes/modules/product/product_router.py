from fastapi import APIRouter, Depends, HTTPException, Query
from modules.product.product_schema import ProductCreate, ProductRead
from core.database import get_session
from sqlmodel import Session
from .product_service import create_product_db, get_product_by_id, list_products

#----------------------------------------------------------
product_router = APIRouter(prefix="/product", tags=["Products"])
#----------------------------------------------------------
#Crear producto
@product_router.post("/", response_model=ProductRead)
def create(product: ProductCreate,
           session: Session = Depends(get_session)):
    return create_product_db(session, product)
#----------------------------------------------------------
#Get por id
@product_router.get("/{product_id}", response_model=ProductRead)
def get_by_id(product_id: int,
              session: Session = Depends(get_session)):
    try:
        return get_product_by_id(session, product_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
#----------------------------------------------------------
#Get lista    
@product_router.get("/", response_model=list[ProductRead])
def get_all(session: Session = Depends(get_session),
            offset: int = 0,
            limit: int = Query(
                default=10, 
                le=100) 
):
    return list_products(session, offset, limit)