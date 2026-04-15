from sqlmodel import SQLModel
#----------------------------------------------------------
class ProductCreate(SQLModel):
    name: str
    price: float
#----------------------------------------------------------
class ProductRead(SQLModel):
    id: int
    name: str
    price: float