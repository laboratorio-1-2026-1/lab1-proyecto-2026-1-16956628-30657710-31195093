from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.evaluacion_biometrica import EvaluacionBiometrica
from app.models.cliente import Cliente
from app.models.entrenador import Entrenador
from app.schemas.evaluacion_biometrica import EvaluacionCreate, EvaluacionUpdate


def crear_evaluacion(db: Session, data: EvaluacionCreate):
    """Crea una evaluación biométrica para un cliente, asignada a un entrenador."""
    # Validar que el cliente existe
    if not db.query(Cliente).filter(Cliente.id == data.cliente_id).first():
        raise HTTPException(404, "Cliente no encontrado")
    
    # Validar que el entrenador existe
    if not db.query(Entrenador).filter(Entrenador.id == data.entrenador_id).first():
        raise HTTPException(404, "Entrenador no encontrado")
    
    evaluacion = EvaluacionBiometrica(**data.model_dump())
    db.add(evaluacion)
    db.commit()
    db.refresh(evaluacion)
    return evaluacion


def listar_evaluaciones(db: Session, skip: int = 0, limit: int = 10, cliente_id: int = None):
    """Listar evaluaciones con filtro opcional por cliente, ordenadas por fecha."""
    query = db.query(EvaluacionBiometrica)
    if cliente_id:
        query = query.filter(EvaluacionBiometrica.cliente_id == cliente_id)
    return query.order_by(EvaluacionBiometrica.fecha.desc()).offset(skip).limit(limit).all()


def obtener_evaluacion(db: Session, evaluacion_id: int):
    """Obtiene una evaluación por su ID."""
    evaluacion = db.query(EvaluacionBiometrica).filter(EvaluacionBiometrica.id == evaluacion_id).first()
    if not evaluacion:
        raise HTTPException(404, "Evaluación no encontrada")
    return evaluacion


def actualizar_evaluacion(db: Session, evaluacion_id: int, data: EvaluacionUpdate):
    """Actualiza una evaluación existente (solo campos enviados)."""
    evaluacion = db.query(EvaluacionBiometrica).filter(EvaluacionBiometrica.id == evaluacion_id).first()
    if not evaluacion:
        raise HTTPException(404, "Evaluación no encontrada")
    for campo, valor in data.model_dump(exclude_unset=True).items():
        setattr(evaluacion, campo, valor)
    db.commit()
    db.refresh(evaluacion)
    return evaluacion
