# Importar todos los modelos para que Alembic los detecte
from app.core.database import Base  # noqa
from app.models.user import User  # noqa
from app.models.species import Species  # noqa
from app.models.tree import Tree  # noqa
from app.models.photo import Photo  # noqa
from app.models.sponsorship import Sponsorship  # noqa
