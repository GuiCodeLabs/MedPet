from fastapi import FastAPI

from app.database import Base, engine
from app.routes import usuario_routes
from app.models import usuario

app = FastAPI(title="MEDPET - Clínica Veterinária")

Base.metadata.create_all(bind=engine)

app.include_router(usuario_routes.router)


@app.get("/")
def home():
    return {"mensagem": "API MEDPET funcionando!"}