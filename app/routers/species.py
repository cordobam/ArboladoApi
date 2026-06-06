from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import get_current_user
from app.schemas.species import SpeciesCreate, SpeciesResponse
from app.services import species_service

router = APIRouter()


@router.get("/", response_model=List[SpeciesResponse],
            summary="Catálogo de especies disponibles")
def list_species(db: Session = Depends(get_db)):
    return species_service.get_all_species(db)


@router.post("/", response_model=SpeciesResponse, status_code=201,
             summary="Agregar especie al catálogo (requiere autenticación)")
def create_species(
    data: SpeciesCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return species_service.create_species(db, data)
