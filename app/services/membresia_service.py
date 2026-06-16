from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.membresia import Membresia
from app.models.cliente import Cliente
from app.models.plan_suscripcion import PlanSuscripcion
from app.schemas.membresia import MembresiaCreate, MembresiaUpdate


def crear_membresia(db: Session, data: MembresiaCreate):
    if not db.query(Cliente).filter(Cliente.id == data.cliente_id).first():
        raise HTTPException(404, "Cliente no encontrado")
    if not db.query(PlanSuscripcion).filter(PlanSuscripcion.id == data.plan_id).first():
        raise HTTPException(404, "Plan no encontrado")
    if data.fecha_inicio >= data.fecha_vencimiento:
        raise HTTPException(409, "La fecha de inicio debe ser menor a la de vencimiento")
    
    membresia = Membresia(**data.model_dump())
    db.add(membresia)
    db.commit()
    db.refresh(membresia)
    return membresia


def listar_membresias(db: Session, skip: int = 0, limit: int = 10, cliente_id: int = None, estado: str = None):
    query = db.query(Membresia)
    if cliente_id:
        query = query.filter(Membresia.cliente_id == cliente_id)
    if estado:
        query = query.filter(Membresia.estado == estado)
    return query.offset(skip).limit(limit).all()


def obtener_membresia(db: Session, membresia_id: int):
    membresia = db.query(Membresia).filter(Membresia.id == membresia_id).first()
    if not membresia:
        raise HTTPException(404, "Membresía no encontrada")
    return membresia


def actualizar_membresia(db: Session, membresia_id: int, data: MembresiaUpdate):
    membresia = db.query(Membresia).filter(Membresia.id == membresia_id).first()
    if not membresia:
        raise HTTPException(404, "Membresía no encontrada")
    for campo, valor in data.model_dump(exclude_unset=True).items():
        setattr(membresia, campo, valor)
    db.commit()
    db.refresh(membresia)
    return membresia