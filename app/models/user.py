import uuid
from sqlalchemy import Column, String, DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base


class User(Base):
    __tablename__ = "users"

    id            = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email         = Column(String, unique=True, nullable=False, index=True)
    password_hash = Column(String, nullable=False)
    name          = Column(String, nullable=False)
    avatar_url    = Column(String, nullable=True)
    created_at    = Column(DateTime(timezone=True), server_default=func.now())

    trees        = relationship("Tree", back_populates="planted_by_user")
    photos       = relationship("Photo", back_populates="uploaded_by_user")
    sponsorships = relationship("Sponsorship", back_populates="user")
