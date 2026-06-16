from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List, Optional
from app.models.database import get_db
from app.models.usuario import Usuario
from app.schemas.evaluacion_biometrica import EvaluacionCreate, EvaluacionUpdate, EvaluacionResponse
from app.services.evaluacion_service import (
    crear_evaluacion, 
    listar_evaluaciones, 
    obtener_evaluacion, 
    actualizar_evaluacion
)
from app.core.dependencies import get_current_user, require_roles

router = APIRouter(prefix="/evaluaciones", tags=["Biométrico"])


@router.post("/", response_model=EvaluacionResponse, status_code=201)
def crear(
    data: EvaluacionCreate,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(require_roles("Administrador", "Entrenador"))
):
    """
    Registrar evaluación biométrica de un cliente.
    """
    return crear_evaluacion(db, data)


@router.get("/", response_model=List[EvaluacionResponse])
def listar(
    skip: int = 0,
    limit: int = 10,
    cliente_id: Optional[int] = None,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_user)
):
    """Listar evaluaciones biométricas."""
    return listar_evaluaciones(db, skip, limit, cliente_id)


@router.get("/{evaluacion_id}", response_model=EvaluacionResponse)
def obtener(
    evaluacion_id: int,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_user)
):
    """Obtener una evaluación por su ID. Autenticado."""
    return obtener_evaluacion(db, evaluacion_id)


@router.patch("/{evaluacion_id}", response_model=EvaluacionResponse)
def actualizar(
    evaluacion_id: int,
    data: EvaluacionUpdate,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(require_roles("Administrador", "Entrenador"))
):
    """Actualizar evaluación biométrica."""
    return actualizar_evaluacion(db, evaluacion_id, data)
