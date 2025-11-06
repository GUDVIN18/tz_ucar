from fastapi import APIRouter
from .incidents.router import router as incidents_router

main_router = APIRouter()


main_router.include_router(
    incidents_router,
    tags=["Инциденты"],
    prefix='/incidents'
)
