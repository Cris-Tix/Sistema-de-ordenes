from sqlmodel import Session, select
from .order_model import Order
from .order_schema import OrderCreate, OrderRead
from modules.product.product_model import Product
from modules.orderItem.order_item_model import OrderItem
#----------------------------------------------------------
#Creacion de la orden
def create_order_db(session: Session, data: OrderCreate) -> Order:

    #Instancia de la orden sin el total
    db_order = Order(user_email=data.user_email, total_amount=0)
    session.add(db_order)
    #flush  da el ID de la orden 
    session.flush() 
    if db_order.id is None:
        raise ValueError("Error al generar el ID de la orden")
    
    total = 0

    #Recorro los productos
    for item in data.items:
        #Traigo el producto para obtener su valor actual
        product = session.get(Product, item.product_id)
        if not product:
            raise ValueError(f"Producto {item.product_id} no encontrado")
        
        #Calculo el subtotal
        subtotal = product.price * item.quantity
        total += subtotal
        
        #Orden item sin cambiar el precio
        db_item = OrderItem(
            order_id= db_order.id,
            product_id=item.product_id,
            quantity=item.quantity,
            unit_price=product.price #Precio unitario del producto
        )
        session.add(db_item)
    
    #Actualizo el total de la orden, hago commit y guardo
    db_order.total_amount = total
    session.commit()
    session.refresh(db_order)
    return db_order
#----------------------------------------------------------
#Trar orden por ID
def get_order_by_id(session: Session, order_id: int) -> Order:
    order = session.get(Order, order_id)

    if not order:
        raise ValueError("No se ha encontrado la orden")
    
    return order
#----------------------------------------------------------
#Obtener la lista de ordenes
def list_order(session: Session, offset: int, limit: int):
    statement = select(Order).offset(offset).limit(limit)
    result = session.exec(statement)

    return result.all()