from pydantic import BaseModel
from uuid import UUID
from datetime import datetime
from typing import Optional
from app.schemas.user import UserResponse


class SponsorshipResponse(BaseModel):
    id: UUID
    tree_id: UUID
    user_id: UUID
    started_at: datetime
    ended_at: Optional[datetime] = None
    active: bool
    user: Optional[UserResponse] = None

    model_config = {"from_attributes": True}
