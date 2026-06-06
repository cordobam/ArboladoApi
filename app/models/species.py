import uuid
from sqlalchemy import Column, String, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.core.database import Base


class Species(Base):
    __tablename__ = "species"

    id              = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    common_name     = Column(String, nullable=False)
    scientific_name = Column(String, nullable=False, unique=True)
    family          = Column(String, nullable=True)
    care_notes      = Column(Text, nullable=True)

    trees = relationship("Tree", back_populates="species")
