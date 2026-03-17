from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base # Importación directa porque ejecutas desde 'app'

class Cliente(Base):
    __tablename__ = "clientes"
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100))
    email = Column(String(100), unique=True)
    vehiculos = relationship("Vehiculo", back_populates="propietario")

class Vehiculo(Base):
    __tablename__ = "vehiculos"
    id = Column(Integer, primary_key=True, index=True)
    placa = Column(String(20), unique=True)
    marca = Column(String(50))
    cliente_id = Column(Integer, ForeignKey("clientes.id"))
    propietario = relationship("Cliente", back_populates="vehiculos")
    ordenes = relationship("OrdenServicio", back_populates="vehiculo")

class OrdenServicio(Base):
    __tablename__ = "ordenes_servicio"
    id = Column(Integer, primary_key=True, index=True)
    descripcion = Column(String(255))
    estado = Column(String(50), default="Pendiente")
    vehiculo_id = Column(Integer, ForeignKey("vehiculos.id"))
    vehiculo = relationship("Vehiculo", back_populates="ordenes")