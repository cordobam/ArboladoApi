from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql://postgres:yo_mec1987@localhost:5432/arbolada"
    SECRET_KEY: str = "cambiar-en-produccion"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24  # 24 horas
    STORAGE_PATH: str = "media/photos"

    class Config:
        env_file = ".env"


settings = Settings()
