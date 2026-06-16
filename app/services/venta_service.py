from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.venta_tienda import VentaTienda
from app.models.detalle_venta import DetalleVenta
from app.models.producto_tienda import ProductoTienda
from app.models.cliente import Cliente
from app.schemas.venta_tienda import VentaCreate


def registrar_venta(db: Session, data: VentaCreate):
    """
    Registra una venta en la tienda con sus detalles.
    """
    # Validar cliente si se proporciona
    if data.cliente_id:
        if not db.query(Cliente).filter(Cliente.id == data.cliente_id).first():
            raise HTTPException(404, "Cliente no encontrado")
    
    # Calcular total y validar stock
    total = 0
    for d in data.detalles:
        producto = db.query(ProductoTienda).filter(ProductoTienda.id == d.producto_id).first()
        if not producto:
            raise HTTPException(404, f"Producto ID {d.producto_id} no encontrado")
        if producto.stock_actual < d.cantidad:
            raise HTTPException(409, f"Stock insuficiente para '{producto.nombre}'")
        total += d.cantidad * d.precio_unitario_aplicado
    
    # Crear venta
    venta = VentaTienda(
        cliente_id=data.cliente_id,
        total=total,
        metodo_pago=data.metodo_pago
    )
    db.add(venta)
    db.flush()  # Obtener venta.id sin commit
    
    # Crear detalles y descontar stock
    for d in data.detalles:
        subtotal = d.cantidad * d.precio_unitario_aplicado
        detalle = DetalleVenta(
            venta_id=venta.id,
            producto_id=d.producto_id,
            cantidad=d.cantidad,
            precio_unitario_aplicado=d.precio_unitario_aplicado,
            subtotal=subtotal
        )
        db.add(detalle)
        
        # Descontar stock
        producto = db.query(ProductoTienda).filter(ProductoTienda.id == d.producto_id).first()
        producto.stock_actual -= d.cantidad
    
    db.commit()
    db.refresh(venta)
    return venta


def listar_ventas(db: Session, skip: int = 0, limit: int = 10):
    """Lista ventas de la tienda."""
    return db.query(VentaTienda).offset(skip).limit(limit).all()


def obtener_venta(db: Session, venta_id: int):
    """Obtiene una venta con sus detalles."""
    venta = db.query(VentaTienda).filter(VentaTienda.id == venta_id).first()
    if not venta:
        raise HTTPException(404, "Venta no encontrada")
    return venta
