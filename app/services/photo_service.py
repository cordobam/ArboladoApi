import os, uuid, shutil
from datetime import datetime, timezone
from typing import List
from uuid import UUID

from fastapi import HTTPException, UploadFile
from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.photo import Photo
from app.models.tree import Tree

ALLOWED_EXTENSIONS = {"jpg", "jpeg", "png", "webp"}
MAX_FILE_SIZE_MB = 10


def _save_file(file: UploadFile) -> str:
    """Guarda el archivo en disco y devuelve la URL pública relativa."""
    ext = file.filename.rsplit(".", 1)[-1].lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(400, detail=f"Formato no permitido. Usar: {ALLOWED_EXTENSIONS}")

    filename = f"{uuid.uuid4()}.{ext}"
    os.makedirs(settings.STORAGE_PATH, exist_ok=True)
    dest = os.path.join(settings.STORAGE_PATH, filename)

    file.file.seek(0, 2)
    size_mb = file.file.tell() / (1024 * 1024)
    if size_mb > MAX_FILE_SIZE_MB:
        raise HTTPException(400, detail=f"La foto supera los {MAX_FILE_SIZE_MB}MB.")
    file.file.seek(0)

    with open(dest, "wb") as f:
        shutil.copyfileobj(file.file, f)

    return f"/media/photos/{filename}"


def upload_photo(
    db: Session,
    tree_id: UUID,
    file: UploadFile,
    notes: str | None,
    height_cm: float | None,
    taken_at: datetime | None,
    current_user,
) -> Photo:
    tree = db.query(Tree).filter(Tree.id == tree_id).first()
    if not tree:
        raise HTTPException(404, detail="Árbol no encontrado.")

    url = _save_file(file)

    photo = Photo(
        tree_id=tree_id,
        uploaded_by=current_user.id,
        url=url,
        height_cm=height_cm,
        notes=notes,
        taken_at=taken_at or datetime.now(timezone.utc),
    )
    db.add(photo)
    db.commit()
    db.refresh(photo)
    return photo


def get_photos_for_tree(db: Session, tree_id: UUID) -> List[Photo]:
    tree = db.query(Tree).filter(Tree.id == tree_id).first()
    if not tree:
        raise HTTPException(404, detail="Árbol no encontrado.")
    return db.query(Photo).filter(Photo.tree_id == tree_id).order_by(Photo.taken_at).all()


def delete_photo(db: Session, photo_id: UUID, current_user) -> None:
    photo = db.query(Photo).filter(Photo.id == photo_id).first()
    if not photo:
        raise HTTPException(404, detail="Foto no encontrada.")
    if str(photo.uploaded_by) != str(current_user.id):
        raise HTTPException(403, detail="Solo quien subió la foto puede eliminarla.")
    # Eliminar archivo físico
    local_path = photo.url.replace("/media/", "", 1)
    if os.path.exists(local_path):
        os.remove(local_path)
    db.delete(photo)
    db.commit()
