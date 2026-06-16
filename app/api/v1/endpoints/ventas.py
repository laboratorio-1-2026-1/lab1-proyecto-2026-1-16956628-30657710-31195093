from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.models.database import get_db
from app.models.usuario import Usuario
from app.schemas.venta_tienda import VentaCreate, VentaResponse
from app.services.venta_service import registrar_venta, listar_ventas, obtener_venta
from app.core.dependencies import require_roles

router = APIRouter(prefix="/ventas", tags=["Tienda"])


@router.post("/", response_model=VentaResponse, status_code=201)
def crear(
    data: VentaCreate, 
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(require_roles("Administrador", "Finanzas"))
    ):
    """Registrar venta. Solo Admin/Finanzas."""
    return registrar_venta(db, data)


@router.get("/", response_model=List[VentaResponse])
def listar(
    skip: int = 0, 
    limit: int = 10, db: 
    Session = Depends(get_db),
    current_user: Usuario = Depends(require_roles("Administrador", "Finanzas"))
    ):
    """Listar ventas. Solo Admin/Finanzas."""
    return listar_ventas(db, skip, limit)


@router.get("/{venta_id}", response_model=VentaResponse)
def obtener(
    venta_id: int, 
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(require_roles("Administrador", "Finanzas"))):
    """Obtener venta por ID. Solo Admin/Finanzas."""
    return obtener_venta(db, venta_id)
