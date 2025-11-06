from pydantic import BaseModel, UUID4, Field
from datetime import datetime
from enum import Enum
from typing import Optional
from enum import Enum


class SourceEnum(str, Enum):
    OPERATOR = "operator"
    MONITORING = "monitoring"
    PARTNER = "partner"

class StatusEnum(str, Enum):
    OPEN = "open"
    PROGRESS = "progress"
    CLOSE = "close"

class IncidentCreate(BaseModel):
    text: str = Field(..., description="Описание инцидента")
    status: Optional[StatusEnum] = Field(StatusEnum.OPEN, description="Статус инцидента")
    source: SourceEnum = Field(..., description="Источник (operator / monitoring / partner)")

class IncidentResponse(BaseModel):
    id: int
    uuid: UUID4
    text: str
    status: Optional[StatusEnum]
    source: Optional[SourceEnum]
    created_at: datetime
    updated_at: Optional[datetime]

class NotFoundIncident(BaseModel):
    status: int = 404
    text: str = "Not Found"