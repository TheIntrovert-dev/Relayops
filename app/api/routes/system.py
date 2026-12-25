from fastapi import APIRouter

from app.core.config import settings

router = APIRouter()


@router.get("/system/info", summary="Get public service information")
def get_system_info() -> dict[str, str]:
    """Return non-sensitive information about this service."""
    return {
        "name": settings.app_name,
        "version": settings.app_version,
        "environment": settings.app_environment,
    }
