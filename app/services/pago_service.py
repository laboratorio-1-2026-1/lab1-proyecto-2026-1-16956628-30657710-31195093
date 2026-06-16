from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.pago import Pago
from app.models.membresia import Membresia
from app.schemas.pago import PagoCreate


def registrar_pago(db: Session, data: PagoCreate):
    if not db.query(Membresia).filter(Membresia.id == data.membresia_id).first():
        raise HTTPException(404, "Membresía no encontrada")
    
    pago = Pago(**data.model_dump())
    db.add(pago)
    db.commit()
    db.refresh(pago)
    return pago


def listar_pagos(db: Session, skip: int = 0, limit: int = 10, membresia_id: int = None):
    query = db.query(Pago)
    if membresia_id:
        query = query.filter(Pago.membresia_id == membresia_id)
    return query.offset(skip).limit(limit).all()


def obtener_pago(db: Session, pago_id: int):
    pago = db.query(Pago).filter(Pago.id == pago_id).first()
    if not pago:
        raise HTTPException(404, "Pago no encontrado")
    return pago
