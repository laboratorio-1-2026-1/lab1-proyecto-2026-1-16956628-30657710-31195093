from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List, Optional
from app.models.database import get_db
from app.models.usuario import Usuario
from app.schemas.pago import PagoCreate, PagoResponse
from app.services.pago_service import registrar_pago, listar_pagos, obtener_pago
from app.core.dependencies import get_current_user, require_roles

router = APIRouter(prefix="/pagos", tags=["Finanzas"])


@router.post("/", response_model=PagoResponse, status_code=201)
def crear(
    data: PagoCreate, 
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(require_roles("Administrador", "Finanzas"))
    ):
    """Crear registro de pago."""
    return registrar_pago(db, data)


@router.get("/", response_model=List[PagoResponse])
def listar(
    skip: int = 0, 
    limit: int = 10, 
    membresia_id: Optional[int] = None,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_user)
    ):
    """Listar pagos."""
    return listar_pagos(db, skip, limit, membresia_id)


@router.get("/{pago_id}", response_model=PagoResponse)
def obtener(
    pago_id: int, 
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_user)
    ):
    """Obtener pago"""
    return obtener_pago(db, pago_id)
