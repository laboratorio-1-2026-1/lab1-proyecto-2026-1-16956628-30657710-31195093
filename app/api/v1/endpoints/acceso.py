from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.models.database import get_db
from app.models.usuario import Usuario
from app.schemas.control_acceso import AccesoEntrada, ControlAccesoResponse
from app.services.control_acceso_service import registrar_entrada, listar_accesos
from app.core.dependencies import get_current_user, require_role

router = APIRouter(prefix="/accesos", tags=["Acceso"])


@router.post("/entrada", response_model=ControlAccesoResponse)
def entrada(
    datos: AccesoEntrada,
    db: Session = Depends(get_db)
):
    """
    Registrar entrada al gimnasio por cédula. (Torniquete).
    """
    return registrar_entrada(db, datos.cedula)


@router.get("/", response_model=List[ControlAccesoResponse])
def listar(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(require_role("Administrador"))
):
    """Listar registros de acceso."""
    return listar_accesos(db, skip, limit)
