from pydantic import BaseModel, Field
from uuid import UUID
from datetime import datetime
from typing import Optional, List
from app.schemas.photo import PhotoResponse
from app.schemas.sponsorship import SponsorshipResponse
from app.schemas.user import PlanterResponse


class TreeCreate(BaseModel):
    common_name: str
    scientific_name: Optional[str] = None
    latitude: float = Field(..., ge=-90, le=90)
    longitude: float = Field(..., ge=-180, le=180)
    address: Optional[str] = None
    height_cm: Optional[float] = Field(None, gt=0)
    status: str = Field("healthy", pattern="^(healthy|needs_care|critical|dead)$")
    description: Optional[str] = None
    planted_at: datetime
    species_id: Optional[UUID] = None


class TreeUpdate(BaseModel):
    common_name: Optional[str] = None
    scientific_name: Optional[str] = None
    address: Optional[str] = None
    height_cm: Optional[float] = Field(None, gt=0)
    status: Optional[str] = Field(None, pattern="^(healthy|needs_care|critical|dead)$")
    description: Optional[str] = None
    species_id: Optional[UUID] = None


class TreeSummary(BaseModel):
    """Versión liviana para el mapa — solo coordenadas y datos clave."""
    id: UUID
    common_name: str
    scientific_name: Optional[str] = None
    latitude: float
    longitude: float
    address: Optional[str] = None
    height_cm: Optional[float] = None
    status: str
    planted_at: datetime
    has_sponsor: bool = False
    photo_count: int = 0

    model_config = {"from_attributes": True}


class TreeResponse(BaseModel):
    """Ficha completa con historial de fotos y padrino activo."""
    id: UUID
    planted_by: UUID
    species_id: Optional[UUID] = None
    common_name: str
    scientific_name: Optional[str] = None
    latitude: float
    longitude: float
    address: Optional[str] = None
    height_cm: Optional[float] = None
    status: str
    description: Optional[str] = None
    planted_at: datetime
    created_at: datetime
    updated_at: datetime
    photos: List[PhotoResponse] = []
    active_sponsorship: Optional[SponsorshipResponse] = None
    planter: Optional[PlanterResponse] = None

    model_config = {"from_attributes": True}
