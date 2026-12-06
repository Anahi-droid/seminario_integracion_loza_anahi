# app/presentation/api/routers/health.py
from fastapi import APIRouter

router = APIRouter(tags=["health"])


@router.get("/health/")
def health_check() -> dict[str, str]:
    """Endpoint de salud del sistema de recursos humanos."""
    return {"status": "ok", "version": "1.0"}