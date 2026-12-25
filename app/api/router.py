from fastapi import APIRouter

from app.api.routes import health, system

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(health.router, tags=["Health"])
api_router.include_router(system.router, tags=["System"])
