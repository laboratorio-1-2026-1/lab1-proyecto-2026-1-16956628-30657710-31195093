from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.models.database import get_db
from app.models.usuario import Usuario
from app.schemas.producto_tienda import ProductoCreate, ProductoUpdate, ProductoResponse
from app.services.producto_service import (
    crear_producto, 
    listar_productos, 
    obtener_producto, 
    actualizar_producto
)
from app.core.dependencies import get_current_user, require_role

router = APIRouter(prefix="/productos", tags=["Tienda"])


@router.post("/", response_model=ProductoResponse, status_code=201)
def crear(
    data: ProductoCreate, 
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(require_role("Administrador"))
    ):
    """Crear producto."""
    return crear_producto(db, data)


@router.get("/", response_model=List[ProductoResponse])
def listar(
    skip: int = 0, 
    limit: int = 10, 
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_user)
    ):
    """Listar productos."""
    return listar_productos(db, skip, limit)


@router.get("/{producto_id}", response_model=ProductoResponse)
def obtener(
    producto_id: int, 
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_user)
    ):
    """Obtener producto."""
    return obtener_producto(db, producto_id)


@router.patch("/{producto_id}", response_model=ProductoResponse)
def actualizar(
    producto_id: int, 
    data: ProductoUpdate, 
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(require_role("Administrador"))
    ):
    """Actualizar producto."""
    return actualizar_producto(db, producto_id, data)

