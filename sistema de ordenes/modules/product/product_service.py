from sqlmodel import Session, select
from .product_model import Product
from .product_schema import ProductCreate

#----------------------------------------------------------
#Crear producto
def create_product_db(session: Session, data: ProductCreate) -> Product:
        product = Product.model_validate(data)

        session.add(product)
        session.commit()
        session.refresh(product)

        return product
#----------------------------------------------------------
#Obtener producto por ID
def get_product_by_id(session: Session, product_id: int) -> Product:
        product = session.get(Product, product_id)

        if not product:
                raise ValueError("Producto no encontrado")
        
        return product
#----------------------------------------------------------
#Traer lista de productos
def list_products(session: Session, offset: int, limit: int):
        statement = select(Product).offset(offset).limit(limit)
        result = session.exec(statement)

        return result.all()
