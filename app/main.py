from fastapi import FastAPI

from app.presentation.api.health import router as health_router 
from app.presentation.api.workflows import router as workflow_router

app = FastAPI(title="AeroTemporal")

app.include_router(health_router)
app.include_router(workflow_router)