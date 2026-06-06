# Arbolado — Backend FastAPI

API REST para registrar, seguir y apadrinar árboles plantados en la ciudad.

## Requisitos
- Python 3.11+
- PostgreSQL 15+

## Instalación

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\\Scripts\\activate
pip install -r requirements.txt
cp .env.example .env            # Editar con tus credenciales
```

## Base de datos

```bash
createdb arbolado_db
alembic upgrade head             # Crea todas las tablas
python seed.py                   # Carga especies nativas (opcional)
```

## Correr el servidor

```bash
uvicorn app.main:app --reload
```

Documentación interactiva: http://localhost:8000/docs

## Endpoints

| Método | Ruta | Descripción |
|--------|------|-------------|
| POST | /auth/register | Registrar usuario |
| POST | /auth/login | Login → JWT |
| GET | /auth/me | Perfil propio |
| GET | /trees | Lista para el mapa |
| GET | /trees/{id} | Ficha completa |
| POST | /trees | Crear árbol 🔒 |
| PUT | /trees/{id} | Editar árbol 🔒 |
| DELETE | /trees/{id} | Eliminar árbol 🔒 |
| GET | /trees/{id}/photos | Historial fotográfico |
| POST | /trees/{id}/photos | Subir foto 🔒 |
| DELETE | /trees/photos/{id} | Eliminar foto 🔒 |
| POST | /sponsorships/{tree_id} | Apadrinar 🔒 |
| DELETE | /sponsorships/{tree_id} | Dejar de apadrinar 🔒 |
| GET | /sponsorships/mine | Mis apadrinamientos 🔒 |
| GET | /species | Catálogo de especies |
| POST | /species | Agregar especie 🔒 |

🔒 Requiere header: `Authorization: Bearer <token>`

## Estructura

```
app/
├── main.py          # FastAPI app + routers
├── core/
│   ├── config.py    # Variables de entorno
│   ├── database.py  # SQLAlchemy + sesión
│   └── security.py  # JWT + hash passwords
├── models/          # Tablas SQLAlchemy
├── schemas/         # Validación Pydantic
├── services/        # Lógica de negocio
└── routers/         # Endpoints HTTP
```
