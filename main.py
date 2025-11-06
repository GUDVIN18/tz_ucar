from fastapi import FastAPI
from app.router import main_router


app = FastAPI(
    title="Microservice TZ",
    version="0.1.0",
    openapi_tags=[{"name": "Инциденты", "description": "Взаимодействие с инцидентами"}],
)
app.include_router(main_router)