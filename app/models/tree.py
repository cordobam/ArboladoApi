import uuid
from sqlalchemy import Column, String, Float, DateTime, ForeignKey, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base


class Tree(Base):
    __tablename__ = "trees"

    id              = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    planted_by      = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    species_id      = Column(UUID(as_uuid=True), ForeignKey("species.id"), nullable=True)
    common_name     = Column(String, nullable=False)
    scientific_name = Column(String, nullable=True)
    latitude        = Column(Float, nullable=False)
    longitude       = Column(Float, nullable=False)
    address         = Column(String, nullable=True)
    height_cm       = Column(Float, nullable=True)
    # healthy | needs_care | critical | dead
    status          = Column(String, default="healthy", nullable=False)
    description     = Column(Text, nullable=True)
    planted_at      = Column(DateTime(timezone=True), nullable=False)
    created_at      = Column(DateTime(timezone=True), server_default=func.now())
    updated_at      = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    planted_by_user = relationship("User", back_populates="trees")
    species         = relationship("Species", back_populates="trees")
    photos          = relationship("Photo", back_populates="tree", order_by="Photo.taken_at")
    sponsorships    = relationship("Sponsorship", back_populates="tree")
