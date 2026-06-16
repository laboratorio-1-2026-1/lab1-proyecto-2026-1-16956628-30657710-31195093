from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.models.database import get_db
from app.models.usuario import Usuario
from app.schemas.plan_suscripcion import PlanCreate, PlanUpdate, PlanResponse
from app.services.plan_service import (
    crear_plan, listar_planes, obtener_plan, actualizar_plan
)
from app.core.dependencies import get_current_user, require_role

router = APIRouter(prefix="/planes", tags=["Finanzas"])


@router.post("/", response_model=PlanResponse, status_code=201)
def crear(
    data: PlanCreate, 
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(require_role("Administrador"))
    ):
    """Crear plan"""
    return crear_plan(db, data)


@router.get("/", response_model=List[PlanResponse])
def listar(
    skip: int = 0, 
    limit: int = 10, 
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_user)
    ):
    """Listar planes"""
    return listar_planes(db, skip, limit)


@router.get("/{plan_id}", response_model=PlanResponse)
def obtener(
    plan_id: int, 
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_user)
    ):
    """Obtener plan"""
    return obtener_plan(db, plan_id)


@router.patch("/{plan_id}", response_model=PlanResponse)
def actualizar(
    plan_id: int, 
    data: PlanUpdate, 
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(require_role("Administrador"))
    ):
    """Actualizar plan"""
    return actualizar_plan(db, plan_id, data)
