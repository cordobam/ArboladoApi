import uuid
from sqlalchemy import Column, Boolean, DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base


class Sponsorship(Base):
    __tablename__ = "sponsorships"

    id         = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    tree_id    = Column(UUID(as_uuid=True), ForeignKey("trees.id", ondelete="CASCADE"), nullable=False)
    user_id    = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    started_at = Column(DateTime(timezone=True), server_default=func.now())
    ended_at   = Column(DateTime(timezone=True), nullable=True)
    active     = Column(Boolean, default=True, nullable=False)

    tree = relationship("Tree", back_populates="sponsorships")
    user = relationship("User", back_populates="sponsorships")
