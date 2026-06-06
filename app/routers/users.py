from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import get_current_user
from app.schemas.user import UserRegister, UserLogin, UserResponse, TokenResponse
from app.services import user_service

router = APIRouter()


@router.post("/register", response_model=UserResponse, status_code=201,
             summary="Registrar usuario nuevo")
def register(data: UserRegister, db: Session = Depends(get_db)):
    return user_service.create_user(db, data)


@router.post("/login", response_model=TokenResponse,
             summary="Iniciar sesión — devuelve JWT")
def login(data: UserLogin, db: Session = Depends(get_db)):
    user, token = user_service.authenticate(db, data.email, data.password)
    return TokenResponse(access_token=token, user=user)


@router.get("/me", response_model=UserResponse,
            summary="Perfil del usuario autenticado")
def me(current_user=Depends(get_current_user)):
    return current_user
