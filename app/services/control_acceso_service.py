from sqlalchemy.orm import Session
from fastapi import HTTPException
from datetime import date
from app.models.control_acceso import ControlAcceso
from app.models.cliente import Cliente
from app.models.membresia import Membresia


def registrar_entrada(db: Session, cedula: str):
    """
    Registra una entrada al gimnasio validando la cédula y membresía.
    """
    # Buscar cliente por cédula
    cliente = db.query(Cliente).filter(Cliente.cedula == cedula).first()
    if not cliente:
        raise HTTPException(404, "Cliente no encontrado")
    
    # Validar membresía activa
    membresia = db.query(Membresia).filter(
        Membresia.cliente_id == cliente.id,
        Membresia.estado == "Activa",
        Membresia.fecha_vencimiento >= date.today()
    ).first()
    
    if not membresia:
        # Registrar acceso denegado
        acceso = ControlAcceso(
            cliente_id=cliente.id,
            acceso_permitido=False,
            observaciones="Membresía vencida o no activa"
        )
        db.add(acceso)
        db.commit()
        db.refresh(acceso)
        raise HTTPException(409, "Acceso denegado: Membresía vencida o no activa")
    
    # Registrar acceso permitido
    acceso = ControlAcceso(
        cliente_id=cliente.id,
        acceso_permitido=True,
        observaciones="Acceso permitido"
    )
    db.add(acceso)
    db.commit()
    db.refresh(acceso)
    return acceso


def listar_accesos(db: Session, skip: int = 0, limit: int = 10):
    """Lista los registros de acceso ordenados por fecha (más recientes primero)."""
    return db.query(ControlAcceso).order_by(ControlAcceso.fecha_hora_entrada.desc()).offset(skip).limit(limit).all()
