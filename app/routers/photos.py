from datetime import datetime
from typing import List, Optional
from uuid import UUID

from fastapi import APIRouter, Depends, File, Form, UploadFile
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import get_current_user
from app.schemas.photo import PhotoResponse
from app.services import photo_service

router = APIRouter()


@router.get("/{tree_id}/photos", response_model=List[PhotoResponse],
            summary="Historial fotográfico de un árbol")
def get_photos(tree_id: UUID, db: Session = Depends(get_db)):
    return photo_service.get_photos_for_tree(db, tree_id)


@router.post("/{tree_id}/photos", response_model=PhotoResponse, status_code=201,
             summary="Subir foto al historial del árbol (requiere autenticación)")
def upload_photo(
    tree_id: UUID,
    file: UploadFile = File(..., description="Imagen JPG, PNG o WEBP (máx. 10MB)"),
    notes: Optional[str] = Form(None, description="Observaciones de esta visita"),
    height_cm: Optional[float] = Form(None, description="Altura medida en esta visita (cm)"),
    taken_at: Optional[datetime] = Form(None, description="Fecha de la foto (ISO 8601). Por defecto: ahora"),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return photo_service.upload_photo(db, tree_id, file, notes, height_cm, taken_at, current_user)


@router.delete("/photos/{photo_id}", status_code=204,
               summary="Eliminar foto (solo quien la subió)")
def delete_photo(
    photo_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    photo_service.delete_photo(db, photo_id, current_user)
