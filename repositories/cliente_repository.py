# repositories/cliente_repository.py
from sqlalchemy.orm import Session
from models import models

class ClienteRepository:
    def create(self, db: Session, nombre: str, email: str):
        db_cliente = models.Cliente(nombre=nombre, email=email)
        db.add(db_cliente)
        db.commit()
        db.refresh(db_cliente)
        return db_cliente

    def get_all(self, db: Session):
        return db.query(models.Cliente).all()