from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os

from app.core.database import Base, engine
from app.routers import trees, users, photos, sponsorships, species

app = FastAPI(
    title="Arbolado API",
    description="API para registrar, seguir y apadrinar árboles plantados en la ciudad.",
    version="1.0.0",
)

# CORS — en producción reemplazar "*" por el dominio real
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Servir fotos subidas como archivos estáticos
os.makedirs("media/photos", exist_ok=True)
app.mount("/media", StaticFiles(directory="media"), name="media")

# Registrar routers
app.include_router(users.router,        prefix="/auth",         tags=["Autenticación"])
app.include_router(trees.router,        prefix="/trees",        tags=["Árboles"])
app.include_router(photos.router,       prefix="/trees",        tags=["Fotos"])
app.include_router(sponsorships.router, prefix="/sponsorships", tags=["Apadrinamiento"])
app.include_router(species.router,      prefix="/species",      tags=["Especies"])


@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)


@app.get("/", tags=["Estado"])
def root():
    return {"status": "ok", "app": "Arbolado API", "version": "1.0.0"}
