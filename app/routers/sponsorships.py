from typing import List
from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import get_current_user
from app.schemas.sponsorship import SponsorshipResponse
from app.services import sponsorship_service

router = APIRouter()


@router.post("/{tree_id}", response_model=SponsorshipResponse, status_code=201,
             summary="Apadrinar un árbol (requiere autenticación)")
def sponsor_tree(
    tree_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return sponsorship_service.sponsor_tree(db, tree_id, current_user)


@router.delete("/{tree_id}", status_code=204,
               summary="Dejar de apadrinar un árbol")
def unsponsor_tree(
    tree_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    sponsorship_service.unsponsor_tree(db, tree_id, current_user)


@router.get("/mine", response_model=List[SponsorshipResponse],
            summary="Árboles que apadrina el usuario autenticado")
def my_sponsorships(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return sponsorship_service.get_my_sponsorships(db, current_user)
