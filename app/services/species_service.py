from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.species import Species
from app.schemas.species import SpeciesCreate


def get_all_species(db: Session) -> list[Species]:
    return db.query(Species).order_by(Species.common_name).all()


def create_species(db: Session, data: SpeciesCreate) -> Species:
    if db.query(Species).filter(Species.scientific_name == data.scientific_name).first():
        raise HTTPException(400, detail="Ya existe una especie con ese nombre científico.")
    sp = Species(**data.model_dump())
    db.add(sp)
    db.commit()
    db.refresh(sp)
    return sp
