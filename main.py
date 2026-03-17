from fastapi import FastAPI
from database import engine, Base
from routers import cliente_router

# Crea las tablas si no existen
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Taller Mecánico API")

# Incluimos el router de clientes
app.include_router(cliente_router.router)

@app.get("/")
def home():
    return {"message": "API de Taller Mecánico funcionando"}