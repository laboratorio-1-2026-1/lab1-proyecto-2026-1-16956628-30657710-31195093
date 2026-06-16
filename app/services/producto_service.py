from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.producto_tienda import ProductoTienda
from app.schemas.producto_tienda import ProductoCreate, ProductoUpdate


def crear_producto(db: Session, data: ProductoCreate):
    """Registra un nuevo producto en la tienda."""
    existe = db.query(ProductoTienda).filter(ProductoTienda.nombre == data.nombre).first()
    if existe:
        raise HTTPException(409, f"El producto '{data.nombre}' ya existe")
    producto = ProductoTienda(**data.model_dump())
    db.add(producto)
    db.commit()
    db.refresh(producto)
    return producto


def listar_productos(db: Session, skip: int = 0, limit: int = 10):
    """Lista productos de la tienda."""
    return db.query(ProductoTienda).offset(skip).limit(limit).all()


def obtener_producto(db: Session, producto_id: int):
    """Obtiene un producto por su ID."""
    producto = db.query(ProductoTienda).filter(ProductoTienda.id == producto_id).first()
    if not producto:
        raise HTTPException(404, "Producto no encontrado")
    return producto


def actualizar_producto(db: Session, producto_id: int, data: ProductoUpdate):
    """Actualiza un producto (solo campos enviados)."""
    producto = db.query(ProductoTienda).filter(ProductoTienda.id == producto_id).first()
    if not producto:
        raise HTTPException(404, "Producto no encontrado")
    for campo, valor in data.model_dump(exclude_unset=True).items():
        setattr(producto, campo, valor)
    db.commit()
    db.refresh(producto)
    return producto
