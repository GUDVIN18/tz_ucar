from sqlalchemy import Table, Column, Integer, String, DateTime, Enum, func
from app.incidents.resources.schemas import SourceEnum, StatusEnum
from sqlalchemy.dialects.postgresql import UUID
from .meta import metadata
import uuid


incidents_table = Table(
    "incidents",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("uuid", UUID(as_uuid=True), unique=True, nullable=False, default=uuid.uuid4),
    Column("text", String, nullable=False),
    Column(
        "status",
        Enum(
            StatusEnum,
            name="status_enum",
            native_enum=False,
            values_callable=lambda e: [x.value for x in e]
        ),
        nullable=True,
    ),
    Column(
        "source",
        Enum(
            SourceEnum,
            name="source_enum",
            native_enum=False,
            values_callable=lambda e: [x.value for x in e]
        ),
        nullable=True,
    ),
    Column("created_at", DateTime, nullable=False, server_default=func.now()),
    Column("updated_at", DateTime, onupdate=func.now()),
)