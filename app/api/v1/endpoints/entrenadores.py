from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.models.database import get_db
from app.models.usuario import Usuario
from app.schemas.entrenador import EntrenadorCreate, EntrenadorUpdate, EntrenadorResponse
from app.services.entrenador_service import (
    crear_entrenador, 
    listar_entrenadores, 
    obtener_entrenador, 
    actualizar_entrenador
)
from app.core.dependencies import get_current_user, require_role

router = APIRouter(prefix="/entrenadores", tags=["Entrenadores"])


@router.post("/", response_model=EntrenadorResponse, status_code=201)
def crear(
    data: EntrenadorCreate, 
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(require_role("Administrador"))
    ):
    """Registrar entrenador."""
    return crear_entrenador(db, data)


@router.get("/", response_model=List[EntrenadorResponse])
def listar(
    skip: int = 0, 
    limit: int = 10, 
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_user)
    ):
    """Listar entrenadores."""
    return listar_entrenadores(db, skip, limit)


@router.get("/{entrenador_id}", response_model=EntrenadorResponse)
def obtener(
    entrenador_id: int, 
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_user)
    ):
    """Obtener entrenador."""
    return obtener_entrenador(db, entrenador_id)


@router.patch("/{entrenador_id}", response_model=EntrenadorResponse)
def actualizar(
    entrenador_id: int, 
    data: EntrenadorUpdate, 
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(require_role("Administrador"))
    ):
    """Actualizar entrenador."""
    return actualizar_entrenador(db, entrenador_id, data)
