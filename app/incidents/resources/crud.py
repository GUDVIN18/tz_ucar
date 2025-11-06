from sqlalchemy import Connection, select, insert, update, literal_column
from typing import List
from core.db.tables import incidents_table
from sqlalchemy.exc import IntegrityError
from ..resources.schemas import (
    IncidentCreate, 
    IncidentResponse, 
    StatusEnum, 
    NotFoundIncident
)


class ActivitiesCRUD:
    def __init__(self, conn):
        self.conn: Connection = conn
    
    def create(self, data: IncidentCreate) -> IncidentResponse:
        query = (
            insert(incidents_table)
            .values(**data.model_dump())
            .returning(literal_column('*'))
        )
        incident = self.conn.execute(query).fetchone()
        self.conn.commit()
        return IncidentResponse.model_validate(dict(incident._mapping))

    def get_all(self, status: StatusEnum) -> List[IncidentResponse]:
        query = (
            select(incidents_table)
            .where(incidents_table.c.status == status.value)
        )
        result = self.conn.execute(query).fetchall()
        return [
            IncidentResponse.model_validate(dict(row._mapping))
            for row in result
        ]

    def update_status(self, incident_id: int, status: StatusEnum) -> IncidentResponse | None:
        query = (
            update(incidents_table)
            .where(incidents_table.c.id == incident_id)
            .values(status=status.value)
            .returning(literal_column('*'))
        )
        result = self.conn.execute(query).fetchone()
        self.conn.commit()

        if result:
            return IncidentResponse.model_validate(dict(result._mapping))
        return NotFoundIncident