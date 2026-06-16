from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.plan_suscripcion import PlanSuscripcion
from app.schemas.plan_suscripcion import PlanCreate, PlanUpdate


def crear_plan(db: Session, data: PlanCreate):
    existe = db.query(PlanSuscripcion).filter(PlanSuscripcion.nombre == data.nombre).first()
    if existe:
        raise HTTPException(409, f"El plan '{data.nombre}' ya existe")
    plan = PlanSuscripcion(**data.model_dump())
    db.add(plan)
    db.commit()
    db.refresh(plan)
    return plan


def listar_planes(db: Session, skip: int = 0, limit: int = 10):
    return db.query(PlanSuscripcion).offset(skip).limit(limit).all()


def obtener_plan(db: Session, plan_id: int):
    plan = db.query(PlanSuscripcion).filter(PlanSuscripcion.id == plan_id).first()
    if not plan:
        raise HTTPException(404, "Plan no encontrado")
    return plan


def actualizar_plan(db: Session, plan_id: int, data: PlanUpdate):
    plan = db.query(PlanSuscripcion).filter(PlanSuscripcion.id == plan_id).first()
    if not plan:
        raise HTTPException(404, "Plan no encontrado")
    for campo, valor in data.model_dump(exclude_unset=True).items():
        setattr(plan, campo, valor)
    db.commit()
    db.refresh(plan)
    return plan