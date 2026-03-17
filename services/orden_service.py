# services/orden_service.py
from sqlalchemy.orm import Session
from models import models

class OrdenService:
    def crear_orden(self, db: Session, vehiculo_id: int, descripcion: str):
        # Aquí podrías agregar validaciones de negocio adicionales
        nueva_orden = models.OrdenServicio(
            vehiculo_id=vehiculo_id, 
            descripcion=descripcion, 
            estado="Recibido"
        )
        db.add(nueva_orden)
        db.commit()
        return nueva_orden