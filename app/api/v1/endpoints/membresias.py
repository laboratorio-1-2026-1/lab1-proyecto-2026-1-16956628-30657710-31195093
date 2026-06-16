from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List, Optional
from app.models.database import get_db
from app.models.usuario import Usuario
from app.schemas.membresia import MembresiaCreate, MembresiaUpdate, MembresiaResponse
from app.services.membresia_service import (
    crear_membresia, 
    listar_membresias, 
    obtener_membresia, 
    actualizar_membresia
)
from app.core.dependencies import get_current_user, require_roles

router = APIRouter(prefix="/membresias", tags=["Finanzas"])


@router.post("/", response_model=MembresiaResponse, status_code=201)
def crear(
    data: MembresiaCreate, 
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(require_roles("Administrador", "Finanzas"))
    ):
    """Crear membresia"""
    return crear_membresia(db, data)


@router.get("/", response_model=List[MembresiaResponse])
def listar(
    skip: int = 0, 
    limit: int = 10, 
    cliente_id: Optional[int] = None,
    estado: Optional[str] = None, db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_user)
    ):
    """Listar membresias"""
    return listar_membresias(db, skip, limit, cliente_id, estado)


@router.get("/{membresia_id}", response_model=MembresiaResponse)
def obtener(
    membresia_id: int, 
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_user)
    ):
    """Obtener membresia."""
    return obtener_membresia(db, membresia_id)


@router.patch("/{membresia_id}", response_model=MembresiaResponse)
def actualizar(
    membresia_id: int, 
    data: MembresiaUpdate, 
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(require_roles("Administrador", "Finanzas"))
    ):
    """Actualizar membresia."""
    return actualizar_membresia(db, membresia_id, data)
