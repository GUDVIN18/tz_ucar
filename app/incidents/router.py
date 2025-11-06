from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from core.db.database import get_conn
from .resources.schemas import (
    IncidentCreate, 
    IncidentResponse, 
    NotFoundIncident,
    StatusEnum
)
from sqlalchemy import Connection
from .resources.crud import ActivitiesCRUD
from typing import List

router = APIRouter()


@router.post(
    "/",
    name="Создать инцидент",
    response_model=IncidentResponse
)
def create_incident(
    data: IncidentCreate,
    conn: Connection = Depends(get_conn)
):
    return ActivitiesCRUD(conn).create(data)


@router.get(
    "/",
    name="Получить список инцидентов",
    response_model=List[IncidentResponse]
)
def get_incidents(
    status: StatusEnum,
    conn: Connection = Depends(get_conn)
):
    return ActivitiesCRUD(conn).get_all(status)


@router.put(
    "/{incident_id}",
    name="Обновить статус инцидента по id",
    response_model=IncidentResponse | NotFoundIncident
)
def update_incident(
    incident_id: int,
    status: StatusEnum,
    conn: Connection = Depends(get_conn)
):
    return ActivitiesCRUD(conn).update_status(incident_id, status)