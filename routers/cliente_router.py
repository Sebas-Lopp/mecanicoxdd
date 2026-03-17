from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List  # <--- ASEGÚRATE DE AÑADIR ESTA LÍNEA
from database import get_db
from models import models
from schemas import schemas

router = APIRouter()

@router.post("/clientes/", response_model=schemas.Cliente, tags=["Clientes"])
def crear_cliente(cliente: schemas.ClienteCreate, db: Session = Depends(get_db)):
    db_cliente = models.Cliente(nombre=cliente.nombre, email=cliente.email)
    db.add(db_cliente)
    db.commit()
    db.refresh(db_cliente)
    return db_cliente

@router.get("/clientes/", response_model=List[schemas.Cliente], tags=["Clientes"])
def listar_clientes(db: Session = Depends(get_db)):
    return db.query(models.Cliente).all()