from typing import List
from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import get_current_user, get_optional_user
from app.schemas.tree import TreeCreate, TreeUpdate, TreeSummary, TreeResponse
from app.services import tree_service

router = APIRouter()


@router.get("/", response_model=List[TreeSummary],
            summary="Listar todos los árboles (para el mapa)")
def list_trees(db: Session = Depends(get_db)):
    return tree_service.get_all_trees(db)


@router.get("/mine", response_model=List[TreeSummary],
            summary="Árboles plantados por el usuario autenticado")
def my_trees(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return tree_service.get_my_trees(db, current_user)


# IMPORTANTE: esta ruta va DESPUÉS de /mine para que "mine" no se
# interprete como tree_id.
@router.get("/{tree_id}", response_model=TreeResponse,
            summary="Ficha completa de un árbol con fotos y padrino")
def get_tree(
    tree_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_optional_user),
):
    # current_user es None si no hay token válido; con sesión se incluye
    # quién plantó el árbol.
    return tree_service.get_tree_by_id(db, tree_id, current_user)


@router.post("/", response_model=TreeResponse, status_code=201,
             summary="Registrar árbol nuevo (requiere autenticación)")
def create_tree(
    data: TreeCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return tree_service.create_tree(db, data, current_user)


@router.put("/{tree_id}", response_model=TreeResponse,
            summary="Actualizar datos de un árbol (solo el creador)")
def update_tree(
    tree_id: UUID,
    data: TreeUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return tree_service.update_tree(db, tree_id, data, current_user)


@router.delete("/{tree_id}", status_code=204,
               summary="Eliminar árbol (solo el creador)")
def delete_tree(
    tree_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    tree_service.delete_tree(db, tree_id, current_user)
