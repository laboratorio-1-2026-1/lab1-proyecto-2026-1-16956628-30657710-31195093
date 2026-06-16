from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.models.database import get_db
from app.models.usuario import Usuario
from app.schemas.cliente import ClienteCreate, ClienteUpdate, ClienteResponse
from app.services.cliente_service import (
    crear_cliente, 
    listar_clientes, 
    obtener_cliente,
    buscar_por_cedula, 
    actualizar_cliente
)
from app.core.dependencies import get_current_user, require_role

router = APIRouter(prefix="/clientes", tags=["Clientes"])


@router.post("/", response_model=ClienteResponse, status_code=201)
def crear(data: ClienteCreate, 
          db: Session = Depends(get_db),
          current_user: Usuario = Depends(require_role("Administrador"))
          ):
    """Registrar un nuevo cliente."""
    return crear_cliente(db, data)


@router.get("/", response_model=List[ClienteResponse])
def listar(
    skip: int = 0, 
    limit: int = 10, 
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_user)
    ):
    """Listar clientes."""
    return listar_clientes(db, skip, limit)


@router.get("/cedula/{cedula}", response_model=ClienteResponse)
def buscar_cedula(
    cedula: str, 
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_user)
    ):
    """Buscar cliente por cédula."""
    return buscar_por_cedula(db, cedula)


@router.get("/{cliente_id}", response_model=ClienteResponse)
def obtener(
    cliente_id: int, 
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_user)):
    """Obtener cliente por ID."""
    return obtener_cliente(db, cliente_id)


@router.patch("/{cliente_id}", response_model=ClienteResponse)
def actualizar(
    cliente_id: int, 
    data: ClienteUpdate, 
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(require_role("Administrador"))
    ):
    """Actualizar cliente."""
    return actualizar_cliente(db, cliente_id, data)
