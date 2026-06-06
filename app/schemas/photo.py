from pydantic import BaseModel
from uuid import UUID
from datetime import datetime
from typing import Optional


class PhotoResponse(BaseModel):
    id: UUID
    tree_id: UUID
    uploaded_by: UUID
    url: str
    height_cm: Optional[float] = None
    notes: Optional[str] = None
    taken_at: datetime
    created_at: datetime

    model_config = {"from_attributes": True}
