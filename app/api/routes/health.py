from fastapi import APIRouter

router = APIRouter()


@router.get("/health", summary="Check API health")
def health_check() -> dict[str, str]:
    """Report whether the API process is responding."""
    return {"status": "healthy"}
