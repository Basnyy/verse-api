from fastapi import APIRouter

from app.api.v1.endpoints.favorites import router as favorites_router
from app.api.v1.endpoints.health import router as health_router
from app.api.v1.endpoints.topics import router as topics_router

router = APIRouter()
router.include_router(health_router)
router.include_router(topics_router)
router.include_router(favorites_router)
