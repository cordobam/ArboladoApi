from typing import List, Optional
from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.tree import Tree
from app.models.photo import Photo
from app.models.sponsorship import Sponsorship
from app.schemas.tree import TreeCreate, TreeUpdate, TreeSummary


def get_all_trees(db: Session) -> List[dict]:
    """Lista liviana para el mapa: incluye conteo de fotos y si tiene padrino."""
    trees = db.query(Tree).all()
    result = []
    for tree in trees:
        photo_count = db.query(Photo).filter(Photo.tree_id == tree.id).count()
        has_sponsor = db.query(Sponsorship).filter(
            Sponsorship.tree_id == tree.id, Sponsorship.active == True
        ).first() is not None
        result.append({
            "id": tree.id,
            "common_name": tree.common_name,
            "scientific_name": tree.scientific_name,
            "latitude": tree.latitude,
            "longitude": tree.longitude,
            "address": tree.address,
            "height_cm": tree.height_cm,
            "status": tree.status,
            "planted_at": tree.planted_at,
            "has_sponsor": has_sponsor,
            "photo_count": photo_count,
        })
    return result


def get_tree_by_id(db: Session, tree_id: UUID) -> Tree:
    tree = db.query(Tree).filter(Tree.id == tree_id).first()
    if not tree:
        raise HTTPException(status_code=404, detail="Árbol no encontrado.")
    # Cargar el sponsor activo
    tree.active_sponsorship = db.query(Sponsorship).filter(
        Sponsorship.tree_id == tree.id, Sponsorship.active == True
    ).first()
    return tree


def create_tree(db: Session, data: TreeCreate, current_user) -> Tree:
    tree = Tree(
        planted_by=current_user.id,
        common_name=data.common_name,
        scientific_name=data.scientific_name,
        latitude=data.latitude,
        longitude=data.longitude,
        address=data.address,
        height_cm=data.height_cm,
        status=data.status,
        description=data.description,
        planted_at=data.planted_at,
        species_id=data.species_id,
    )
    db.add(tree)
    db.commit()
    db.refresh(tree)
    return tree


def update_tree(db: Session, tree_id: UUID, data: TreeUpdate, current_user) -> Tree:
    tree = db.query(Tree).filter(Tree.id == tree_id).first()
    if not tree:
        raise HTTPException(status_code=404, detail="Árbol no encontrado.")
    if str(tree.planted_by) != str(current_user.id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Solo el creador puede editar este árbol.",
        )
    for field, value in data.model_dump(exclude_none=True).items():
        setattr(tree, field, value)
    db.commit()
    db.refresh(tree)
    return tree


def delete_tree(db: Session, tree_id: UUID, current_user) -> None:
    tree = db.query(Tree).filter(Tree.id == tree_id).first()
    if not tree:
        raise HTTPException(status_code=404, detail="Árbol no encontrado.")
    if str(tree.planted_by) != str(current_user.id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Solo el creador puede eliminar este árbol.",
        )
    db.delete(tree)
    db.commit()
