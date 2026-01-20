from __future__ import annotations

from contextlib import asynccontextmanager
from fastapi import FastAPI

from app.routers.health import router as health_router
from app.routers.topics import router as topics_router
from app.routers.favorites import router as favorites_router
from app.services.bible_api import BibleApiClient


bible_client = BibleApiClient()


@asynccontextmanager
async def lifespan(app: FastAPI):
    await bible_client.start()
    topics_router.bible_client = bible_client  # attach
    yield
    await bible_client.close()


app = FastAPI(title="Verse Topics API", version="1.0.0", lifespan=lifespan)

app.include_router(health_router)
app.include_router(topics_router)
app.include_router(favorites_router)
