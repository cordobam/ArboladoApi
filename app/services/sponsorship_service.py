from datetime import datetime, timezone
from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.sponsorship import Sponsorship
from app.models.tree import Tree


def sponsor_tree(db: Session, tree_id: UUID, current_user) -> Sponsorship:
    tree = db.query(Tree).filter(Tree.id == tree_id).first()
    if not tree:
        raise HTTPException(404, detail="Árbol no encontrado.")

    # Verificar si ya apadrina este árbol
    existing = db.query(Sponsorship).filter(
        Sponsorship.tree_id == tree_id,
        Sponsorship.user_id == current_user.id,
        Sponsorship.active == True,
    ).first()
    if existing:
        raise HTTPException(400, detail="Ya apadrinas este árbol.")

    # Desactivar padrino anterior si existe
    prev = db.query(Sponsorship).filter(
        Sponsorship.tree_id == tree_id,
        Sponsorship.active == True,
    ).first()
    if prev:
        prev.active = False
        prev.ended_at = datetime.now(timezone.utc)

    new_sponsor = Sponsorship(
        tree_id=tree_id,
        user_id=current_user.id,
    )
    db.add(new_sponsor)
    db.commit()
    db.refresh(new_sponsor)
    return new_sponsor


def unsponsor_tree(db: Session, tree_id: UUID, current_user) -> None:
    sponsorship = db.query(Sponsorship).filter(
        Sponsorship.tree_id == tree_id,
        Sponsorship.user_id == current_user.id,
        Sponsorship.active == True,
    ).first()
    if not sponsorship:
        raise HTTPException(404, detail="No apadrinas este árbol actualmente.")

    sponsorship.active = False
    sponsorship.ended_at = datetime.now(timezone.utc)
    db.commit()


def get_my_sponsorships(db: Session, current_user) -> list[Sponsorship]:
    return db.query(Sponsorship).filter(
        Sponsorship.user_id == current_user.id,
        Sponsorship.active == True,
    ).all()
