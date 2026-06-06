import uuid
from sqlalchemy import Column, String, Float, DateTime, ForeignKey, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base


class Photo(Base):
    __tablename__ = "photos"

    id           = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    tree_id      = Column(UUID(as_uuid=True), ForeignKey("trees.id", ondelete="CASCADE"), nullable=False)
    uploaded_by  = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    url          = Column(String, nullable=False)
    height_cm    = Column(Float, nullable=True)
    notes        = Column(Text, nullable=True)
    taken_at     = Column(DateTime(timezone=True), nullable=False)
    created_at   = Column(DateTime(timezone=True), server_default=func.now())

    tree             = relationship("Tree", back_populates="photos")
    uploaded_by_user = relationship("User", back_populates="photos")
