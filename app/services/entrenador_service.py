from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.entrenador import Entrenador
from app.models.usuario import Usuario
from app.schemas.entrenador import EntrenadorCreate, EntrenadorUpdate


def crear_entrenador(db: Session, data: EntrenadorCreate):
    """Registra un nuevo entrenador asociado a un usuario existente."""
    usuario = db.query(Usuario).filter(Usuario.id == data.usuario_id).first()
    if not usuario:
        raise HTTPException(404, "Usuario no encontrado")
    
    existe = db.query(Entrenador).filter(Entrenador.usuario_id == data.usuario_id).first()
    if existe:
        raise HTTPException(409, "El usuario ya es un entrenador")
    
    entrenador = Entrenador(**data.model_dump())
    db.add(entrenador)
    db.commit()
    db.refresh(entrenador)
    return entrenador


def listar_entrenadores(db: Session, skip: int = 0, limit: int = 10):
    """Lista todos los entrenadores."""
    return db.query(Entrenador).offset(skip).limit(limit).all()


def obtener_entrenador(db: Session, entrenador_id: int):
    """Obtiene un entrenador por su ID."""
    entrenador = db.query(Entrenador).filter(Entrenador.id == entrenador_id).first()
    if not entrenador:
        raise HTTPException(404, "Entrenador no encontrado")
    return entrenador


def actualizar_entrenador(db: Session, entrenador_id: int, data: EntrenadorUpdate):
    """Actualiza datos de un entrenador."""
    entrenador = db.query(Entrenador).filter(Entrenador.id == entrenador_id).first()
    if not entrenador:
        raise HTTPException(404, "Entrenador no encontrado")
    for campo, valor in data.model_dump(exclude_unset=True).items():
        setattr(entrenador, campo, valor)
    db.commit()
    db.refresh(entrenador)
    return entrenador
