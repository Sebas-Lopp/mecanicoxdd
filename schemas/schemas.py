from pydantic import BaseModel
from typing import List, Optional

class OrdenBase(BaseModel):
    descripcion: str
    estado: str = "Pendiente"

class OrdenCreate(OrdenBase):
    vehiculo_id: int

class Orden(OrdenBase):
    id: int
    class Config:
        from_attributes = True

class VehiculoBase(BaseModel):
    placa: str
    marca: str

class VehiculoCreate(VehiculoBase):
    cliente_id: int

class Vehiculo(VehiculoBase):
    id: int
    ordenes: List[Orden] = []
    class Config:
        from_attributes = True

class ClienteBase(BaseModel):
    nombre: str
    email: str

class ClienteCreate(ClienteBase):
    pass

class Cliente(ClienteBase):
    id: int
    vehiculos: List[Vehiculo] = []
    class Config:
        from_attributes = True