from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.cliente import Cliente
from app.models.usuario import Usuario
from app.schemas.cliente import ClienteCreate, ClienteUpdate


def crear_cliente(db: Session, data: ClienteCreate):
    """Registra un nuevo cliente asociado a un usuario existente."""
    # Validar que el usuario existe
    usuario = db.query(Usuario).filter(Usuario.id == data.usuario_id).first()
    if not usuario:
        raise HTTPException(404, "Usuario no encontrado")
    
    # Validar que el usuario no sea ya un cliente
    existe = db.query(Cliente).filter(Cliente.usuario_id == data.usuario_id).first()
    if existe:
        raise HTTPException(409, "El usuario ya es un cliente")
    
    # Validar cédula única
    cedula_existe = db.query(Cliente).filter(Cliente.cedula == data.cedula).first()
    if cedula_existe:
        raise HTTPException(409, "La cédula ya está registrada")
    
    cliente = Cliente(**data.model_dump())
    db.add(cliente)
    db.commit()
    db.refresh(cliente)
    return cliente


def listar_clientes(db: Session, skip: int = 0, limit: int = 10):
    """Lista todos los clientes con paginación."""
    return db.query(Cliente).offset(skip).limit(limit).all()


def obtener_cliente(db: Session, cliente_id: int):
    """Obtiene un cliente por su ID."""
    cliente = db.query(Cliente).filter(Cliente.id == cliente_id).first()
    if not cliente:
        raise HTTPException(404, "Cliente no encontrado")
    return cliente


def buscar_por_cedula(db: Session, cedula: str):
    """Busca un cliente por su número de cédula (para control de acceso)."""
    cliente = db.query(Cliente).filter(Cliente.cedula == cedula).first()
    if not cliente:
        raise HTTPException(404, "Cliente no encontrado")
    return cliente


def actualizar_cliente(db: Session, cliente_id: int, data: ClienteUpdate):
    """Actualiza datos de un cliente (solo campos enviados)."""
    cliente = db.query(Cliente).filter(Cliente.id == cliente_id).first()
    if not cliente:
        raise HTTPException(404, "Cliente no encontrado")
    for campo, valor in data.model_dump(exclude_unset=True).items():
        setattr(cliente, campo, valor)
    db.commit()
    db.refresh(cliente)
    return cliente
