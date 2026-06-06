from pydantic import BaseModel
from uuid import UUID
from typing import Optional


class SpeciesCreate(BaseModel):
    common_name: str
    scientific_name: str
    family: Optional[str] = None
    care_notes: Optional[str] = None


class SpeciesResponse(BaseModel):
    id: UUID
    common_name: str
    scientific_name: str
    family: Optional[str] = None
    care_notes: Optional[str] = None

    model_config = {"from_attributes": True}
