from fastapi import FastAPI
from core.database import create_db_and_tables
from contextlib import asynccontextmanager
from modules.order.order_router import order_router
from modules.orderItem.order_item_router import order_item_router
from modules.product.product_router import product_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield
    print("aplicacion finalizada")

app = FastAPI(
    title="FastAPI Sistema de ordenes",
    version="1.0.0",
    description=(
        "Proyecto practicando relaciones y fastapi\n\n"
    ),
    lifespan=lifespan,)

app.include_router(order_router)
app.include_router(order_item_router)
app.include_router(product_router)
