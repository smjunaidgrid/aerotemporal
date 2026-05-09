from fastapi import FastAPI

from app.presentation.api.health import router as health_router 

app = FastAPI(title="AeroTemporal")

app.include_router(health_router)